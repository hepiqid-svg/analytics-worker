import argparse
import logging
import os
import sys
from analytics_worker import worker

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def main():
    # Parse command-line arguments
    parser = argparse.ArgumentParser(description='Analytics Worker')
    parser.add_argument('-c', '--config', help='Path to configuration file', required=True)
    args = parser.parse_args()

    # Check if configuration file exists
    if not os.path.exists(args.config):
        logger.error(f'Configuration file {args.config} does not exist')
        sys.exit(1)

    # Load configuration
    config = worker.load_config(args.config)

    # Run worker
    worker.run(config)

if __name__ == '__main__':
    main()