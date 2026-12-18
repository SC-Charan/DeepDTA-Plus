export type BindingCategory =
  | "Very High Binding"
  | "High Binding"
  | "Moderate Binding"
  | "No Significant Binding";

export interface PredictionRequest {
  smiles?: string;
  compound_name?: string;
  protein_sequence: string;
  target_name?: string;
}

export interface BaselineComparison {
  model: string;
  ci: number;
  mse: number;
  r2m: number;
  aupr: number;
}

export interface ResidueInteraction {
  pos: number;
  residue: string;
  score: number; // 0 to 1 normalized interaction attention
  isPocket?: boolean;
  annotation?: string; // Biological pocket annotation e.g. Gatekeeper, Hinge, DFG
}

export interface KinaseSelectivityItem {
  kinase: string;
  family: string;
  pkd: number;
  kd_nM: number;
  isPrimary?: boolean;
}

export interface PredictionResult {
  id: string;
  compound_name?: string;
  smiles: string;
  target_name?: string;
  protein_sequence: string;
  pkd: number;
  kd_nM: number;
  uncertainty: number;
  confidence_index: number;
  binds: boolean;
  binding_level: BindingCategory;
  binding_explanation: string;
  created_at: string;
  is_mock?: boolean;
  source?: "model" | "mock";
  baselines: BaselineComparison[];
  residues: ResidueInteraction[];
  selectivity?: KinaseSelectivityItem[];
}

export interface BatchItem {
  id: string;
  compound_name: string;
  smiles: string;
  target_id: string;
  target_sequence: string;
  pkd?: number;
  kd_nM?: number;
  uncertainty?: number;
  binding_level?: BindingCategory;
  source?: "model" | "mock";
  status: "pending" | "processing" | "completed" | "failed";
  error?: string;
}

export interface HistoryItem {
  id: string;
  compound_name: string;
  smiles: string;
  target_id: string;
  target_name: string;
  protein_sequence: string;
  pkd: number;
  kd_nM: number;
  uncertainty: number;
  binding_level: BindingCategory;
  source?: "model" | "mock";
  status: "completed" | "failed";
  created_at: string;
  notes?: string;
}

export interface ChemicalPreset {
  name: string;
  category: string;
  smiles: string;
  formula: string;
  weight: number;
  description: string;
}

export interface ProteinPreset {
  id: string;
  name: string;
  uniprot: string;
  organism: string;
  length: number;
  sequence: string;
  description: string;
}

export interface EngineStatus {
  online: boolean;
  model_version: string;
  dataset: string;
  device: "cuda" | "cpu" | "mock-v8";
  latency_ms: number;
  mode: "pytorch-remote" | "mock-client";
}
