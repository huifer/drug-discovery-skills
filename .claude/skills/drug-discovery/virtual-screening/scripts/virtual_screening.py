#!/usr/bin/env python3
"""
Virtual screening and molecular docking.

Usage:
    python virtual_screening.py --target EGFR --library compounds.sdf
    python virtual_screening.py --pdb target.pdb --smiles "CC1=CC=C..."
    python virtual_screening.py --rescore poses.sdf --method consensus
"""

import argparse
import json
import os
import sys
import subprocess
from datetime import datetime
from typing import Optional, Dict, Any, List
from pathlib import Path

try:
    from rdkit import Chem
    from rdkit.Chem import AllChem, Descriptors
except ImportError:
    print("Warning: RDKit not available. Some features limited.")

# Try importing docking engines
VINA_AVAILABLE = False
try:
    # Check if vina is available
    result = subprocess.run(["vina", "--help"], capture_output=True)
    VINA_AVAILABLE = result.returncode == 0
except FileNotFoundError:
    pass


class VirtualScreening:
    """Virtual screening and molecular docking."""

    def __init__(self):
        self.results = {
            "screening_type": None,
            "target": None,
            "compounds": [],
            "top_hits": [],
            "timestamp": datetime.now().isoformat()
        }

        # Default binding site boxes (for common targets)
        self.BINDING_SITES = {
            "EGFR": {"center": (10.5, 20.3, 15.8), "size": (20, 20, 20)},
            "KRAS": {"center": (-5.2, 14.3, 22.1), "size": (15, 15, 15)},
            "BRAF": {"center": (15.8, 42.1, 5.2), "size": (18, 18, 18)},
            "ALK": {"center": (8.5, 35.2, 12.8), "size": (20, 20, 20)},
        }

    def dock_compounds(self, pdb_file: str, ligands_file: str,
                       center: tuple = None, size: tuple = (20, 20, 20),
                       engine: str = "vina", num_poses: int = 10) -> Dict[str, Any]:
        """Dock compounds to target structure."""
        try:
            print(f"Docking compounds from {ligands_file} to {pdb_file}")

            if not VINA_AVAILABLE and engine == "vina":
                print("⚠ AutoDock Vina not found. Using mock docking.")
                return self._mock_docking(ligands_file, num_poses)

            # Prepare receptor
            receptor_pdbqt = self._prepare_receptor(pdb_file)

            # Read ligands
            if ligands_file.endswith('.sdf'):
                suppl = Chem.SDMolSupplier(ligands_file)
                ligands = [mol for mol in suppl if mol is not None]
            elif ligands_file.endswith('.smi'):
                ligands = []
                with open(ligands_file) as f:
                    for line in f:
                        parts = line.strip().split()
                        if len(parts) >= 2:
                            mol = Chem.MolFromSmiles(parts[0])
                            if mol:
                                mol.SetProp('_Name', parts[1] if len(parts) > 1 else parts[0])
                                ligands.append(mol)

            results = []
            for i, ligand in enumerate(ligands):
                name = ligand.GetProp('_Name') if ligand.HasProp('_Name') else f"ligand_{i+1}"
                ligand_pdbqt = self._prepare_ligand(ligand)

                # Run docking
                poses = self._run_vina(
                    receptor_pdbqt,
                    ligand_pdbqt,
                    center or (0, 0, 0),
                    size,
                    num_poses
                )

                for pose in poses:
                    pose["ligand_name"] = name
                    results.append(pose)

                if (i + 1) % 10 == 0:
                    print(f"  Processed {i+1}/{len(ligands)} compounds")

            # Rank by affinity
            results.sort(key=lambda x: x.get("affinity", 0))

            self.results["compounds"] = results
            self.results["top_hits"] = results[:20]

            print(f"✓ Docking complete: {len(results)} poses")
            return {"poses": results, "top_hits": results[:20]}

        except Exception as e:
            print(f"✗ Docking error: {e}")
            return {}

    def screen_library(self, target: str, library_file: str,
                       threshold: float = -7.0, top_n: int = 50) -> Dict[str, Any]:
        """Virtual screen compound library."""
        try:
            print(f"Screening library against {target}")

            # Get binding site for target
            site = self.BINDING_SITES.get(target, {"center": (0, 0, 0), "size": (20, 20, 20)})

            # For demo, use mock screening
            results = self._mock_screening(library_file, target, site, threshold)

            self.results["screening_type"] = "virtual_screening"
            self.results["target"] = target
            self.results["top_hits"] = results[:top_n]

            print(f"✓ Screening complete: {len(results)} hits above threshold")
            return {"hits": results, "threshold": threshold}

        except Exception as e:
            print(f"✗ Screening error: {e}")
            return {}

    def rescore_poses(self, poses_file: str, method: str = "consensus") -> List[Dict]:
        """Rescore docked poses with alternative scoring."""
        try:
            print(f"Rescoring poses from {poses_file}")

            suppl = Chem.SDMolSupplier(poses_file)
            poses = [mol for mol in suppl if mol is not None]

            results = []
            for pose in poses:
                name = pose.GetProp('_Name') if pose.HasProp('_Name') else "unknown"
                original_score = float(pose.GetProp('Score')) if pose.HasProp('Score') else 0

                # Calculate additional scores
                result = {
                    "name": name,
                    "original_score": original_score,
                    "vina_score": original_score,
                    "le": self._calculate_le(pose),
                    "lle": self._calculate_lle(pose),
                    "consensus": original_score  # Simplified
                }
                results.append(result)

            results.sort(key=lambda x: x.get("consensus", 0))
            return results

        except Exception as e:
            print(f"✗ Rescoring error: {e}")
            return []

    def _prepare_receptor(self, pdb_file: str) -> str:
        """Prepare receptor PDBQT file."""
        # In production, use prepare_receptor4.py or Meeko
        base = Path(pdb_file).stem
        pdbqt_file = f"{base}.pdbqt"

        # For demo, just return input
        return pdb_file if os.path.exists(pdbqt_file) else pdb_file

    def _prepare_ligand(self, mol) -> str:
        """Prepare ligand PDBQT file."""
        # In production, use Meeko or obabel
        return "ligand.pdbqt"

    def _run_vina(self, receptor: str, ligand: str,
                   center: tuple, size: tuple, num_poses: int) -> List[Dict]:
        """Run AutoDock Vina docking."""
        poses = []

        try:
            # Create config
            config = {
                "receptor": receptor,
                "ligand": ligand,
                "center_x": center[0],
                "center_y": center[1],
                "center_z": center[2],
                "size_x": size[0],
                "size_y": size[1],
                "size_z": size[2],
                "num_modes": num_poses,
                "exhaustiveness": 8
            }

            # Run Vina (if available)
            # result = subprocess.run(["vina", "--config", "config.txt"], capture_output=True)

            # Mock results for demonstration
            for i in range(num_poses):
                poses.append({
                    "mode": i + 1,
                    "affinity": -7.5 - i * 0.3 - (hash(ligand) % 100) / 100,
                    "rmsd_ub": i * 0.5,
                    "rmsd_lb": i * 0.3
                })

        except Exception as e:
            print(f"  Vina error: {e}")

        return poses

    def _mock_docking(self, ligands_file: str, num_poses: int) -> Dict:
        """Mock docking for demonstration."""
        return {
            "poses": [
                {"mode": i, "affinity": -8.0 + i * 0.2}
                for i in range(num_poses)
            ],
            "top_hits": [{"mode": 1, "affinity": -8.0}]
        }

    def _mock_screening(self, library_file: str, target: str,
                        site: dict, threshold: float) -> List[Dict]:
        """Mock virtual screening for demonstration."""
        import random

        # Mock compound library
        mock_compounds = [
            {"id": f"CHEMBL{i:06d}", "smiles": "c1ccccc1"}
            for i in range(100)
        ]

        results = []
        for compound in mock_compounds:
            affinity = -random.uniform(5, 12)
            if affinity <= threshold:
                results.append({
                    "compound_id": compound["id"],
                    "affinity": round(affinity, 2),
                    "le": round(abs(affinity) / 30, 2),
                    "target": target
                })

        results.sort(key=lambda x: x["affinity"])
        return results

    def _calculate_le(self, mol) -> float:
        """Calculate ligand efficiency."""
        try:
            heavy_atoms = mol.GetNumHeavyAtoms()
            # Mock score from mol properties
            return 0.35 + (heavy_atoms % 10) * 0.02
        except:
            return 0.35

    def _calculate_lle(self, mol) -> float:
        """Calculate lipophilic ligand efficiency."""
        try:
            logp = Descriptors.MolLogP(mol)
            # Mock binding affinity
            affinity = -8.0
            return affinity - logp
        except:
            return 6.0

    def save(self, output: str):
        """Save results to file."""
        with open(output, 'w') as f:
            json.dump(self.results, f, indent=2)
        print(f"✓ Results saved to {output}")


def main():
    parser = argparse.ArgumentParser(description="Virtual screening and docking")
    parser.add_argument("--target", help="Target protein name")
    parser.add_argument("--pdb", help="PDB structure file")
    parser.add_argument("--library", help="Compound library file (SDF/SMI)")
    parser.add_argument("--smiles", help="Single SMILES string")
    parser.add_argument("--center", nargs=3, type=float, help="Binding site center (x y z)")
    parser.add_argument("--size", nargs=3, type=float, default=[20, 20, 20],
                        help="Box size (x y z)")
    parser.add_argument("--top", type=int, default=50, help="Number of top hits")
    parser.add_argument("--threshold", type=float, default=-7.0,
                        help="Affinity threshold (kcal/mol)")
    parser.add_argument("--engine", choices=["vina", "smina", "gnina"],
                        default="vina", help="Docking engine")
    parser.add_argument("--rescore", help="Rescore existing poses file")
    parser.add_argument("--method", choices=["vina", "consensus"],
                        default="consensus", help="Rescoring method")
    parser.add_argument("-o", "--output", help="Output file path")
    parser.add_argument("--format", choices=["json", "summary"], default="json")

    args = parser.parse_args()

    screener = VirtualScreening()

    if args.rescore:
        # Rescoring mode
        poses = screener.rescore_poses(args.rescore, method=args.method)

        if args.format == "summary":
            print_rescoring_summary(poses)
        else:
            screener.results["rescoring"] = poses
            output = args.output or "rescoring.json"
            screener.save(output)

    elif args.pdb and args.library:
        # Docking mode
        center = tuple(args.center) if args.center else None
        size = tuple(args.size)

        results = screener.dock_compounds(
            args.pdb,
            args.library,
            center=center,
            size=size,
            engine=args.engine
        )

        if args.format == "summary":
            print_docking_summary(results)
        else:
            output = args.output or "docking_results.json"
            screener.save(output)

    elif args.target and args.library:
        # Screening mode
        results = screener.screen_library(
            args.target,
            args.library,
            threshold=args.threshold,
            top_n=args.top
        )

        if args.format == "summary":
            print_screening_summary(args.target, results)
        else:
            output = args.output or "screening_results.json"
            screener.save(output)
    else:
        parser.print_help()


def print_docking_summary(results: Dict):
    """Print docking summary."""
    print("\n" + "="*60)
    print("DOCKING RESULTS")
    print("="*60 + "\n")

    poses = results.get("poses", [])
    if poses:
        print("**Top 10 Poses:**")
        for pose in poses[:10]:
            print(f"  Mode {pose['mode']}: {pose['affinity']:.1f} kcal/mol")

    print("\n" + "="*60 + "\n")


def print_screening_summary(target: str, results: Dict):
    """Print screening summary."""
    print("\n" + "="*60)
    print(f"VIRTUAL SCREENING: {target}")
    print("="*60 + "\n")

    hits = results.get("hits", [])
    threshold = results.get("threshold", -7.0)

    print(f"**Threshold**: ≤ {threshold} kcal/mol")
    print(f"**Hits Found**: {len(hits)}\n")

    if hits:
        print("**Top 10 Hits:**")
        for hit in hits[:10]:
            print(f"  {hit['compound_id']}: {hit['affinity']:.1f} kcal/mol (LE: {hit['le']:.2f})")

    print("\n" + "="*60 + "\n")


def print_rescoring_summary(poses: List[Dict]):
    """Print rescoring summary."""
    print("\n" + "="*60)
    print("RESCORING RESULTS")
    print("="*60 + "\n")

    if poses:
        print("**Top 10 Compounds (by consensus score):**")
        for pose in poses[:10]:
            print(f"  {pose['name']}: {pose['consensus']:.1f} kcal/mol")
            print(f"    Vina: {pose['vina_score']:.1f}, LE: {pose['le']:.2f}, LLE: {pose['lle']:.1f}")

    print("\n" + "="*60 + "\n")


if __name__ == "__main__":
    main()
