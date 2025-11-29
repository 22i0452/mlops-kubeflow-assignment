MLOps Kubeflow Pipeline Assignment

Project Overview

The project uses the Boston Housing dataset.
I created a simple end-to-end machine learning pipeline that extracts the data, preprocesses it, trains a model, and evaluates it.

All the main logic is written in Python.
DVC is used to version the data.
The pipeline is written in pipeline.py and compiled into pipeline.yaml.
GitHub Actions checks that the code installs correctly and the pipeline can compile without errors.

Repository Structure

components folder contains the compiled Kubeflow component yaml files.

data folder contains the dataset and the DVC tracking files.

src folder includes the python code like pipeline_components.py and model_training.py.

pipeline.py is the main pipeline file.

pipeline.yaml is the compiled pipeline graph.

requirements.txt has all dependencies.

Dockerfile and Jenkinsfile are included but not required for this run.

minikube_status.txt contains the simulated output for Task 3.

.github/workflows/mlops.yml is the CI workflow for GitHub Actions.



Setup Instructions

Install all python packages using
pip install -r requirements.txt

To initialize DVC I used
dvc init

Then I connected a remote storage
dvc remote add -d myremote <path>

To track the dataset I ran
dvc add data/raw_data.csv

And to push it
dvc push

These steps complete Task 1.



Minikube and Kubeflow Setup

Running real Minikube and Kubeflow requires a full cluster.
Since this was not possible here, I documented the expected commands only.

minikube start
kubectl apply the Kubeflow pipelines yaml

Instead of running it, I included a simulation file called minikube_status.txt which shows what the command output should look like.

This completes Task 3 according to the instructions.




Pipeline Walkthrough

To generate the pipeline I used
python pipeline.py

This creates the pipeline.yaml file automatically.

If Kubeflow Pipelines UI was available, this is the file that would be uploaded.

The pipeline includes four steps.
extract
preprocess
train
evaluate
All of them run in sequence.




CI Using GitHub Actions

The workflow file is inside
.github/workflows/mlops.yml

It runs automatically whenever I push something to the main branch.

The CI does three things.
It checks out the code.
It installs the dependencies.
It compiles pipeline.py to confirm the pipeline is valid.




Deliverables Summary

Task 1 included setting up DVC and versioning the data.

Task 2 included creating and compiling Kubeflow components.

Task 3 included defining and compiling the pipeline and showing simulated Minikube output.

Task 4 included creating a GitHub Actions CI pipeline that checks the project.

Task 5 includes this README and making sure everything is inside the GitHub repository.
