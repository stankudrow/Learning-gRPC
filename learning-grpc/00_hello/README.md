# Hello, (g)RPC and Proto(col) Buf(fers)

For reproducibility and convenience reasons, please [cd](https://www.man7.org/linux/man-pages/man1/cd.1p.html) to the current directory where this README is located. Make sure the virtual environment is activated.

## Table of Contents

- [Prerequisites](#prerequisites)
- [References](#references)

### Prerequisites

The protocol buffer file is [hello_grpc/hello.proto](./hello_grpc/hello.proto). I created a separate [hello_lib](./hello_lib) directory to store the generated code.

Generating files using [protoc](https://protobuf.dev/programming-guides/proto3/#generating) compiler:
```shell
(Learning-gRPC) ╭─... ~/Projects/Learning-gRPC/learning-grpc/00_hello  ‹quickstart*›
╰─➤  python3 -m grpc.tools.protoc -I hello_grpc --python_betterproto2_out=hello_lib hello.proto --python_betterproto2_opt=server_generation=async,client_generation=async
Writing __init__.py
Writing hello_grpc/__init__.py
```

The `-I` option specifies the directory to search for imports, that is why specifying only the proto file name is enough. As you can see, I chose to generate only `async`hronous versions of the gRPC stub and server.

The directory has two main scripts:

- hello.py -> a simple gRPC server and client (both asynchronous);
- messages.py -> various scenarios of parsing/serialising gRPC messages.

These scripts, like the files in the [hello_grpc](./hello_grpc) or [hello_lib](./hello_lib) directories, contain valuable (I hope so) comments.

## References

- [betterproto2/Getting-Started](https://betterproto.github.io/python-betterproto2/getting-started/)
- [grpclib](https://pypi.org/project/grpclib/)
