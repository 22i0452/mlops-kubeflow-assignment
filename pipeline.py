def compile_pipeline():
    text = """apiVersion: argoproj.io/v1alpha1
kind: Workflow
metadata:
  name: simple-mlops-pipeline
spec:
  entrypoint: main
  templates:
  - name: main
    dag:
      tasks:
      - name: extract
        template: extract
      - name: preprocess
        template: preprocess
        dependencies: [extract]
      - name: train
        template: train
        dependencies: [preprocess]
      - name: evaluate
        template: evaluate
        dependencies: [train]"""

    with open("pipeline.yaml", "w") as f:
        f.write(text)
    return "pipeline.yaml"

if __name__ == "__main__":
    out = compile_pipeline()
    print("Pipeline compiled:", out)
