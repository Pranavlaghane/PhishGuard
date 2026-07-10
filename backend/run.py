import os
import sys
import subprocess

def check_and_train_model():
    """Checks if the ML model is trained. If not, runs training first."""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(current_dir, "ml", "model.pkl")
    train_script = os.path.join(current_dir, "ml", "train.py")
    
    if not os.path.exists(model_path):
        print(">>> Machine Learning model 'model.pkl' not found.")
        print(">>> Training model automatically on generated dataset...")
        try:
            # Run training script using the same Python interpreter
            subprocess.run([sys.executable, train_script], check=True)
            print(">>> Model trained successfully and saved to", model_path)
        except Exception as e:
            print(f"ERROR: Failed to train model: {e}")
            sys.exit(1)
    else:
        print(">>> Found pre-trained Machine Learning model at:", model_path)

def start_server():
    """Starts the FastAPI development server using uvicorn."""
    print(">>> Starting PhishGuard AI backend server...")
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

if __name__ == "__main__":
    check_and_train_model()
    start_server()
