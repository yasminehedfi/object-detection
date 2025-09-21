from roboflow import Roboflow

# Initialize Roboflow with your API key
rf = Roboflow(api_key="EbYFBMi1SXq9rHE8JOix")  # Replace with your Roboflow API key

# Access your dataset project on Roboflow
project = rf.workspace("aaa").project("pp-bz7ke")  # Replace with your project and workspace name

# Download the dataset in YOLOv5 format (version 1)
dataset = project.version("1").download("yolov5")  # Replace "1" with the version number if necessary

