
import os

try:
    import grpc
except ImportError as exc:
    raise SystemExit(
        "gRPC could not load. Activate the project virtual environment and "
        "resolve Windows Application Control policy for cygrpc.pyd."
    ) from exc

import inventory_pb2
import inventory_pb2_grpc


def run():
    address = os.getenv("GRPC_SERVER_ADDRESS", "localhost:50051")
    timeout = float(os.getenv("GRPC_TIMEOUT", "3"))

    with grpc.insecure_channel(address) as channel:
        stub = inventory_pb2_grpc.InventoryServiceStub(channel)

        try:
            response = stub.CheckStock(
                inventory_pb2.StockRequest(product_id=42),
                timeout=timeout
            )
            print("Available:", response.available)
            print("Quantity:", response.quantity)
        except grpc.RpcError as error:
            print("gRPC error:", error.code())
            print("Details:", error.details())


if __name__ == "__main__":
    run()
