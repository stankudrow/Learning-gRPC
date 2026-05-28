# Learning-gRPC

Learning (g)RPC and Protocol Buffers in my own way.

## Table of Contents

- [Introduction](#introduction)
- [Quickstart notes](#quickstart-notes)

### Introduction

[gRPC](https://grpc.io/) is an open-source Remote Procedure Call (RPC) framework initiated by Google (that is what `g` stands for originally). By default, gRPC uses [Protocol Buffers](https://protobuf.dev/overview/) (also created and open-sourced by Google) as both its Interface Definition Language (IDL) and as its underlying message interchange format. Protocol Buffers are a language-neutral, platform-neutral extensible mechanism for serialising structured data.

In gRPC, a client application can **directly call a method on a server application on a different machine as if it were a local object**. One can define a gRPC server in, let's say, C++ and clients (stubs), implemented in different languages like Python, Java and others that support gRPC, can invoke server's methods.

![gRPC-server-and-stubs](./images/gRPC-server-stubs.svg)

From now on, the default Protocol Buffers will be used to write specifications where servers, clients, (payload) messages, data structures and other related things are defined. These specification files are plain text file with a *.proto* extension.

### Quickstart notes

1. I'll [Quickstart](https://grpc.io/docs/languages/python/) with Python programming language which is the main one for me.
2. I'll describe specifications with Protocol Buffers version 3 [proto3](https://protobuf.dev/programming-guides/proto3/).
3. I'll use [betterproto2](https://betterproto.github.io/python-betterproto2/) as a protobuf compiler and interpreter.
4. I'll manage Python projects with [uv](https://docs.astral.sh/uv/), including virtual environments ([venv](https://docs.astral.sh/uv/pip/environments/)s)

So, creating a virtual environment (pay attention to the [.python-version](./.python-version) file where the main Python interpreter version is specified):

```shell
╭─... ~/Projects/Learning-gRPC  ‹quickstart*›
╰─➤  uv venv
Using CPython 3.12.10
Creating virtual environment at: .venv
Activate with: source .venv/bin/activate
╭─... ~/Projects/Learning-gRPC  ‹quickstart*›
╰─➤  source .venv/bin/activate
(Learning-gRPC) ╭─... ~/Projects/Learning-gRPC  ‹quickstart*›
╰─➤
```

I would like to have the [pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/) file and so uv will create it for me.

```shell
(Learning-gRPC) ╭─... ~/Projects/Learning-gRPC  ‹quickstart*›
╰─➤  uv init --bare
Initialized project `learning-grpc`
```

Now, proceeding with installing the [required dependencies](https://betterproto.github.io/python-betterproto2/getting-started/). I could have used [uv pip install](https://docs.astral.sh/uv/pip/packages/) command, but I prefer [uv add](https://docs.astral.sh/uv/concepts/projects/dependencies/) because it adds dependencies to both [pyproject.toml](./pyproject.toml) and [uv.lock](./uv.lock) files (the latter will be created automatically by uv):

```shell
(Learning-gRPC) ╭─... ~/Projects/Learning-gRPC  ‹quickstart*›
╰─➤  uv add grpcio-tools betterproto2_compiler grpclib
Resolved 18 packages in 646ms
Prepared 7 packages in 426ms
Installed 7 packages in 10ms
 + betterproto2-compiler==0.10.1
 + grpcio-tools==1.80.0
 + grpclib==0.4.9
 + h2==4.3.0
 + hpack==4.1.0
 + hyperframe==6.1.0
 + multidict==6.7.1
```

And also some extra dependencies:

```shell
(Learning-gRPC) ╭─... ~/Projects/Learning-gRPC  ‹quickstart*›
╰─➤  uv add --group lint ruff ty
Resolved 19 packages in 455ms
Prepared 1 package in 737ms
Installed 1 package in 6ms
 + ty==0.0.39
(Learning-gRPC) ╭─... ~/Projects/Learning-gRPC  ‹quickstart*›
╰─➤  uv add --group test pytest pytest-asyncio pytest-random-order
Resolved 27 packages in 288ms
Prepared 2 packages in 146ms
Installed 7 packages in 23ms
 + iniconfig==2.3.0
 + packaging==26.2
 + pluggy==1.6.0
 + pygments==2.20.0
 + pytest==9.0.3
 + pytest-asyncio==1.4.0
 + pytest-random-order==1.2.0
```

Asynchronous clients rely on the [grpclib](https://pypi.org/project/grpclib/) package, see [betterprpto2/Getting-Started](https://betterproto.github.io/python-betterproto2/getting-started/) page.

That is all for now. The basic hello-world example is available [here](./learning-grpc/00_hello).
