import grpc
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "intent_grpc"))

from . import intent_grpc
import app.clients.intent_grpc.intent_service_pb2 as pb2
import app.clients.intent_grpc.intent_service_pb2_grpc as pb2_grpc

class GrpcIntentClient:
    def __init__(self, host: str, port: int):
        self.channel = grpc.insecure_channel(f"{host}:{port}")
        self.stub = pb2_grpc.IntentServiceStub(self.channel)

    def recognize(self, message: str) -> dict:
        response = self.stub.IntentRecognizer(pb2.IntentRequest(message=message))
        return {
            "intent": response.intent,
            "confidence": response.confidence,
            "reason": response.reason
        }