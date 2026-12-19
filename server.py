
from concurrent import futures

try:
    import grpc
except ImportError as exc:
    raise SystemExit(
        "gRPC could not load. Activate the project virtual environment and "
        "resolve Windows Application Control policy for cygrpc.pyd."
    ) from exc

import inventory_pb2
import inventory_pb2_grpc


class InventoryService(
    inventory_pb2_grpc.InventoryServiceServicer
):

    def CheckStock(self, request, context):

        # Simulated inventory database
        inventory = {
            42: 10,
            99: 0,
            105: 25
        }

        # Find the requested product
        quantity = inventory.get(request.product_id, 0)

        # Return the response
        return inventory_pb2.StockResponse(
            available=quantity > 0,
            quantity=quantity
        )


def serve():
    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=10)
    )

    inventory_pb2_grpc.add_InventoryServiceServicer_to_server(
        InventoryService(),
        server
    )

    bound_port = server.add_insecure_port("[::]:50051")
    if bound_port != 50051:
        raise RuntimeError("Could not bind the gRPC server to port 50051")

    server.start()

    print("Inventory gRPC server running on port 50051")

    server.wait_for_termination()


if __name__ == "__main__":
    serve()
