import asyncio
import logging
from contextlib import suppress
from uuid import uuid4

from grpclib.client import Channel
from grpclib.server import Server
from grpclib.utils import graceful_exit
from hello_lib.hello_grpc import (
    EchoerServiceBase,
    EchoerServiceStub,
    EchoRequest,
    EchoResponse,
    Uuid,
)

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
LOGGER = logging.getLogger(__name__)


# I have to implement the concrete server class
class Echoer(EchoerServiceBase):
    async def echo(self, message: EchoRequest) -> EchoResponse:
        uid = uuid4()
        return EchoResponse(
            id=Uuid(value=uid.bytes),
            text=message.text,
            length=len(message.text),
        )


is_server_started_event = asyncio.Event()


async def run_server(
    start_event: asyncio.Event, *, host: str = "localhost", port: int = 50051
) -> None:
    server = Server([Echoer()])
    # Note: graceful_exit isn't supported in Windows
    with graceful_exit([server]):
        await server.start(host, port)
        LOGGER.info("Serving on %s:%d", host, port)
        start_event.set()
        try:
            await server.wait_closed()
        except asyncio.CancelledError:
            LOGGER.info("The Server task has been cancelled")
            server.close()
            await server.wait_closed()
        finally:
            LOGGER.info("Stopped serving on %s:%d", host, port)


async def main() -> None:
    host, port = "127.0.0.1", 50051
    server_task = asyncio.create_task(
        run_server(is_server_started_event, host=host, port=port)
    )
    LOGGER.info("Waiting for the server to start...")
    await is_server_started_event.wait()
    LOGGER.info("The server has been started.")

    async with Channel(host, port) as channel:
        stub = EchoerServiceStub(channel)
        for message in ("", "Hello, gRPC and ProtoBuf!"):
            request = EchoRequest(text=message)
            LOGGER.info("Sending request: %s", request)
            response = await stub.echo(request, timeout=3)
            LOGGER.info("Received response: %s", response)

    server_task.cancel()
    with suppress(asyncio.CancelledError):
        await server_task


asyncio.run(main())
