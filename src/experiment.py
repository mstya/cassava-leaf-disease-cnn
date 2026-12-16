import mlflow
import yaml
import subprocess
import hashlib

from pathlib import Path
from src.config_helpers import read_yaml

def get_git_info():
    commit = subprocess.check_output(
        ["git", "rev-parse", "HEAD"],
        text=True
    ).strip()

    branch = subprocess.check_output(
        ["git", "branch", "--show-current"],
        text=True
    ).strip()

    dirty = subprocess.call(
        ["git", "diff", "--quiet"]
    ) != 0

    return {
        "git_commit": commit,
        "git_branch": branch,
        "git_dirty": str(dirty)
    }

def start_experiment(config_path, config, experiment_name):
    mlflow.set_tracking_uri("http://127.0.0.1:5000")
    mlflow.set_experiment(experiment_name)

    run = mlflow.start_run(run_name=config['meta']['run_name'])

    mlflow.log_params({
        "model_name": config["model"]["name"],
        "learning_rate": config["training"]["learning_rate"],
        "batch_size": config["training"]["batch_size"],
        "epochs": config["training"]["epochs"],
        "optimizer": config["training"]["optimizer"],
        "image_size": config["dataset"]["image_size"],
        "seed": config["seed"],
    })

    mlflow.set_tags(dict(get_git_info(), **config['meta']['tags']))

    mlflow.log_artifact(config_path)

    return run, config

def save_hashes(checkpoint_dir, image_hash_path):
    for name in ("best", "last"):
        checkpoint_path = checkpoint_dir / f"{name}.pt"
        with checkpoint_path.open("rb") as file:
            sha256 = hashlib.file_digest(file, "sha256").hexdigest()
        mlflow.log_param(f"{name}_checkpoint_sha256", sha256)

    with open(image_hash_path, "r") as text_file:
        images_hash = text_file.readline()
        mlflow.log_param(f"images_hash_sha256", images_hash)

def record_epoch_metrics():
    mlflow.log_metrics({
        "train_loss": train_loss,
        "train_accuracy": train_accuracy,
        "val_loss": val_loss,
        "val_accuracy": val_accuracy,
        "precision": precision.mean(),
        "recall": recall.mean(),
        "f1": f1.mean(),
    },
        step=epoch + 1,
    )
    mlflow.log_table({
        "class": list(class_labels),
        "precision": precision.tolist(),
        "recall": recall.tolist(),
        "f1": f1.tolist(),
        "support": support.tolist(),
        'epoch': epoch + 1,
    },
        artifact_file="validation/per_class_metrics.json",
    )