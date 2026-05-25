import grpc
from concurrent import futures
import intent_service_pb2
import intent_service_pb2_grpc
from app.nodes.intent_node import detect_intent
from app.core.settings import settings

class IntentServiceServicer(intent_service_pb2_grpc.IntentServiceServicer):
    def IntentRecognizer(self, request, context):
        print(f"[IntentService] Received: {request.message}")
        result = detect_intent(request.message)
        return intent_service_pb2.IntentResponse(
            intent=result["intent"],
            confidence=result["confidence"],
            reason=result["reason"]
        )

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    intent_service_pb2_grpc.add_IntentServiceServicer_to_server(
        IntentServiceServicer(), server
    )
    server.add_insecure_port(f"[::]:{settings.grpc_port}")
    print(f"[IntentService] gRPC server started on port {settings.grpc_port}")
    server.start()
    server.wait_for_termination()

if __name__ == "__main__":
    serve()