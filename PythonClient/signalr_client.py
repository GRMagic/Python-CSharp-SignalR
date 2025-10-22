from signalrcore.hub_connection_builder import HubConnectionBuilder
import logging

logger = logging.getLogger(__name__)

class SignalRClient:
    def __init__(self, url):
        self.url = url
        self.connection = None
     
    def start_connection(self):
        try:
            self.connection = (HubConnectionBuilder()
            .with_url(self.url, options={"verify_ssl": False})
            .with_automatic_reconnect({
                "type": "raw",
                "keep_alive_interval": 5,
                "reconnect_interval": 10,
                "max_attempts": 5
            })
            .build())
            
            # Register handlers 
            self.connection.on("PythonFunction", self.python_function)
            self.connection.on_open(self.on_connected)
            self.connection.on_close(self.on_disconnected)
            self.connection.on_error(self.on_error)
            
            # Start connection
            self.connection.start()
            logger.info("Connected with SignalR server!")
          
        except Exception as e:
            logger.error(f"Connection error: {e}", exc_info=True)
    
    def stop_connection(self):
        if self.connection:
            self.connection.stop()
            logger.info("Connection stopped!")
    
    def on_connected(self):
        logger.info("Connected!")
    
    def on_disconnected(self):
        logger.warning("Disconnected!")

    def on_error(self, error):
        logger.error(f"SignalR error: {error}")
    
    def python_function(self, args):
        logger.info(f"python_function called with parameter: {args}")
    
    def call_csharp_function(self, parameter):
        if self.connection:
            logger.debug(f"Requesting CSharpFunction call with parameter: {parameter}")
            self.connection.send("CSharpFunction", [parameter])
