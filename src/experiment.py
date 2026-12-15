import mlflow
import yaml
import subprocess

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
    # config = read_yaml(config_path)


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
