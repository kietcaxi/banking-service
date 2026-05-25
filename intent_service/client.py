import grpc
import intent_service_pb2
import intent_service_pb2_grpc

def test_intent(message: str, host="localhost", port=50051):
    channel = grpc.insecure_channel(f"{host}:{port}")
    stub = intent_service_pb2_grpc.IntentServiceStub(channel)
    response = stub.IntentRecognizer(
        intent_service_pb2.IntentRequest(message=message)
    )
    print(f"Intent: {response.intent}")
    print(f"Confidence: {response.confidence}")
    print(f"Reason: {response.reason}")

if __name__ == "__main__":
    test_intent("I want to check my account balance")