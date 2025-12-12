import os
import argparse
from src.utils import get_device, setup_logger
from src.data_loader import load_and_preprocess_data
from src.model import IncomeClassifier
from src.trainer import Trainer

def parse_args():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description='Income Prediction with GPU Acceleration using Deep Learning',
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    parser.add_argument(
        '--train-path',
        type=str,
        default='adult/adult.data',
        help='Path to training data file'
    )
    parser.add_argument(
        '--test-path',
        type=str,
        default='adult/adult.test',
        help='Path to test data file'
    )
    parser.add_argument(
        '--batch-size',
        type=int,
        default=64,
        help='Batch size for training and evaluation'
    )
    parser.add_argument(
        '--epochs',
        type=int,
        default=20,
        help='Number of training epochs'
    )
    parser.add_argument(
        '--learning-rate',
        type=float,
        default=0.001,
        help='Learning rate for optimizer'
    )
    parser.add_argument(
        '--log-dir',
        type=str,
        default='logs',
        help='Directory for log files'
    )
    parser.add_argument(
        '--log-file',
        type=str,
        default='execution.log',
        help='Name of log file'
    )
    return parser.parse_args()

def main():
    args = parse_args()
    
    logger = setup_logger(log_dir=args.log_dir, log_file=args.log_file)
    logger.info("=== Starting Income Prediction Training ===")
    logger.info(f"Arguments: {vars(args)}")
    
    device = get_device()
    logger.info(f"Using device: {device}")
    
    try:
        train_loader, test_loader, input_dim = load_and_preprocess_data(
            args.train_path, args.test_path, args.batch_size
        )
        logger.info("Data loaded successfully.")
        logger.info(f"Input dimension: {input_dim}")
    except Exception as e:
        logger.error(f"Failed to load data: {e}")
        return

    model = IncomeClassifier(input_dim)
    logger.info(f"Model created with input dimension: {input_dim}")
    
    trainer = Trainer(model, device, logger, args.learning_rate)
    trainer.train(train_loader, args.epochs)
    accuracy = trainer.evaluate(test_loader)
    
    logger.info("=== Training Completed ===")
    logger.info(f"Final Test Accuracy: {accuracy:.2f}%")

if __name__ == "__main__":
    main()
