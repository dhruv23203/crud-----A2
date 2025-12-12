# Income Prediction with GPU Acceleration using Deep Learning

This project demonstrates the application of Deep Learning and GPU acceleration to predict income levels based on census data. It uses the Adult dataset to classify individuals as earning above or below $50,000 per year.

## Features
- **Deep Neural Network**: A Multi-Layer Perceptron (MLP) built with PyTorch.
- **GPU Acceleration**: Utilizes Metal Performance Shaders (MPS) on macOS, CUDA on NVIDIA GPUs, or CPU fallback.
- **Command-Line Interface**: Fully configurable via command-line arguments.
- **Comprehensive Logging**: Detailed execution logs for monitoring and debugging.

## Project Structure
```
.
├── adult/                    # Adult dataset files
│   ├── adult.data           # Training data
│   └── adult.test           # Test data
├── logs/                     # Execution logs
│   └── execution.log        # Training and evaluation logs
├── src/                      # Source code modules
│   ├── data_loader.py       # Data loading and preprocessing
│   ├── model.py             # Neural network architecture
│   ├── trainer.py           # Training and evaluation logic
│   └── utils.py             # Utility functions (device detection, logging)
├── main.py                   # Entry point with command-line interface
├── Pipfile                   # Python dependencies (pipenv)
├── Pipfile.lock             # Locked dependency versions
└── README.md                # This file
```

## Requirements
- Python 3.10+
- PyTorch (with MPS/CUDA support if available)
- Pandas
- Scikit-learn
- NumPy
- Pipenv (for dependency management)

## Installation

### Using Pipenv (Recommended)

1. **Install Pipenv** (if not already installed):
    ```bash
    pip install pipenv
    ```

2. **Install dependencies**:
    ```bash
    pipenv install
    ```

3. **Activate the virtual environment**:
    ```bash
    pipenv shell
    ```

### Alternative: Using pip

1. **Create a virtual environment**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

2. **Install dependencies**:
    ```bash
    pip install torch numpy matplotlib pillow pandas scikit-learn
    ```

## Usage

### Basic Usage

Run with default parameters:
```bash
python main.py
```

### Command-Line Arguments

The script accepts the following command-line arguments:

```bash
python main.py [OPTIONS]
```

**Options:**
- `--train-path PATH`: Path to training data file (default: `adult/adult.data`)
- `--test-path PATH`: Path to test data file (default: `adult/adult.test`)
- `--batch-size SIZE`: Batch size for training and evaluation (default: `64`)
- `--epochs N`: Number of training epochs (default: `20`)
- `--learning-rate LR`: Learning rate for optimizer (default: `0.001`)
- `--log-dir DIR`: Directory for log files (default: `logs`)
- `--log-file FILE`: Name of log file (default: `execution.log`)
- `--help`: Show help message and exit

### Examples

**Custom epochs and batch size:**
```bash
python main.py --epochs 50 --batch-size 128
```

**Custom data paths:**
```bash
python main.py --train-path data/train.csv --test-path data/test.csv
```

**Custom learning rate:**
```bash
python main.py --learning-rate 0.0005 --epochs 30
```

**Full customization:**
```bash
python main.py --train-path adult/adult.data \
               --test-path adult/adult.test \
               --batch-size 128 \
               --epochs 30 \
               --learning-rate 0.0005 \
               --log-dir logs \
               --log-file my_training.log
```

### Viewing Logs

Execution logs are saved to `logs/execution.log` by default. You can view them with:
```bash
tail -f logs/execution.log
```

Or on Windows:
```powershell
Get-Content logs/execution.log -Wait
```

## Model Architecture

The model is a feedforward neural network with the following architecture:

- **Input Layer**: Matches the number of features after preprocessing (typically 13 features)
- **Hidden Layer 1**: 64 neurons with Batch Normalization, ReLU activation, and 30% Dropout
- **Hidden Layer 2**: 32 neurons with Batch Normalization, ReLU activation, and 30% Dropout
- **Hidden Layer 3**: 16 neurons with Batch Normalization and ReLU activation
- **Output Layer**: Single neuron with Sigmoid activation for binary classification

**Key Features:**
- Batch Normalization for stable training
- Dropout layers (30%) for regularization to prevent overfitting
- ReLU activation functions for non-linearity
- Sigmoid output for binary classification probability

## Training Details

- **Loss Function**: Binary Cross-Entropy (BCELoss)
- **Optimizer**: Adam optimizer
- **Device Detection**: Automatically selects MPS (macOS), CUDA (NVIDIA GPU), or CPU
- **Data Preprocessing**:
  - Handles missing values
  - Encodes categorical variables
  - Standardizes numerical features
  - Binary encoding of target variable (>50K = 1, <=50K = 0)

## Expected Results

With default settings, the model typically achieves:
- **Training Loss**: ~0.34 after 20 epochs
- **Test Accuracy**: ~84-85%

Training time varies by hardware:
- **MPS (macOS)**: ~30 seconds for 20 epochs
- **CUDA (NVIDIA GPU)**: ~15-20 seconds for 20 epochs
- **CPU**: ~2-5 minutes for 20 epochs

## Building and Execution

This project uses Python and requires no compilation. The build process is handled automatically by pip/pipenv during installation.

### Build Instructions

1. Ensure Python 3.10+ is installed
2. Install dependencies (see Installation section above)
3. Ensure the `adult/` directory contains the dataset files

### Execution Instructions

1. Navigate to the project directory
2. Activate the virtual environment (if using pipenv: `pipenv shell`)
3. Run: `python main.py` or use command-line arguments as needed

## Dataset

The project uses the Adult dataset (also known as the Census Income dataset), which is publicly available and commonly used for binary classification tasks. The dataset contains demographic and employment information used to predict whether an individual's income exceeds $50K/year.

## License

This project is for educational purposes.
