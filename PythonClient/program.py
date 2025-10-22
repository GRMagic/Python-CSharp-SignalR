from signalr_client import SignalRClient
import logging
import time

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)


if __name__ == "__main__":
    hub_url = "http://localhost:5010/exampleHub"
    client = SignalRClient(hub_url)
 
    try:
        client.start_connection()
        logger.info("Waiting for messages (Ctrl+C to exit)")
        
        while True:
            time.sleep(5)
            try:
                client.call_csharp_function("Hello from the Python!")
            except Exception as e:
                logger.error(f"Error calling CSharpFunction: {e}", exc_info=True)

   
    except KeyboardInterrupt:
        logger.info("Shutting down gracefully...")
    finally:
        client.stop_connection()
