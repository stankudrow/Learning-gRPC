import logging
from uuid import uuid4

from betterproto2 import Casing
from hello_lib.hello_grpc import EchoResponse, Uuid

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
LOGGER = logging.getLogger(__name__)

LOGGER.warning(
    "Playing with EchoResponse.to_dict(casing=Casing.SNAKE) variants.\n"
)

response = EchoResponse(text="!", length=1)
LOGGER.info("Response1 - no id specified: %s", response)
map = response.to_dict(casing=Casing.SNAKE)
LOGGER.info("The id field is omitted: %s\n", map)

# For message fields, the field is not set by default.
# Its exact value is language-dependent.
# https://protobuf.dev/programming-guides/proto3/#default

response = EchoResponse(id=None, text="?", length=1)
LOGGER.info("Response2 - id is None: %s", response)
map = response.to_dict(casing=Casing.SNAKE)
LOGGER.info("The id field is not serialised: %s\n", map)

# Message fields are either set explicitly like Uuid(value=...) or not.
# If not - set to None or omitted - they are not serialised.

guid = Uuid(value=uuid4().bytes)
# Without bytes ->TypeError: a bytes-like object is required, not 'UUID'

response = EchoResponse(id=guid, text="!?", length=2)
LOGGER.info("Response3 - id is explicitly set: %s", response)
map = response.to_dict(casing=Casing.SNAKE)
LOGGER.info("You can see the id field: %s\n", map)

guid = Uuid(value=uuid4().bytes)
response = EchoResponse(id=guid, text="^")
LOGGER.info("Response4 - the optional length field is ommitted: %s", response)
map = response.to_dict(casing=Casing.SNAKE)
LOGGER.info("Not included in the dictionary: %s\n", map)

guid = Uuid(value=uuid4().bytes)
response = EchoResponse(id=guid, text="^", length=0)
LOGGER.info("Response5 - the optional length field is set to 0: %s", response)
map = response.to_dict(casing=Casing.SNAKE)
LOGGER.info("0 is not default None -> included: %s\n", map)

guid = Uuid(value=uuid4().bytes)
response = EchoResponse(id=guid, length=0)
LOGGER.info("Response6 - the text field is omitted: %s", response)
map = response.to_dict(casing=Casing.SNAKE)
LOGGER.info("Not included in the dictionary: %s\n", map)

guid = Uuid(value=uuid4().bytes)
response = EchoResponse(id=guid, text=None, length=0)  # type: ignore
# You can assign None, yet type checker is not happy about this
LOGGER.info("Response7 - the text field is set to None: %s", response)
map = response.to_dict(casing=Casing.SNAKE)
LOGGER.info("The text field appears to be None in the dictionary: %s", map)
LOGGER.info("Accessing EchoResponse.text -> %s!\n", response.text)

guid = Uuid(value=uuid4().bytes)
response = EchoResponse(id=guid, text="", length=0)
# This case will be interesting: text is apparently set,
# but its value is an empty string which is evaluated to False.
# And this field won't be included in the dictionary like it was not set at all!
# So, I cannot distinguish the two cases when:
# 1) the field was not set
# 2) the field was set to a zero-length string (fallbaack default value).
# And it contrasts with the length field which can be set to 0.
# This is the power of optional keyword for a message field.
LOGGER.info("Response8 - text field is an empty string: %s", response)
map = response.to_dict(casing=Casing.SNAKE)
LOGGER.info("An empty string is the default value -> omitted: %s", map)
LOGGER.info("Accessing EchoResponse.text ->  %s!\n", response.text)


LOGGER.warning(
    "Playing with EchoResponse.to_dict(include_default_values=True) variants.\n"
)

response = EchoResponse()
LOGGER.info("Response9 - really empty message: %s", response)
map = response.to_dict(include_default_values=True)
LOGGER.info("All default values are present: %s\n", map)

guid = Uuid(value=uuid4().bytes)
response = EchoResponse(id=guid, length=0)
# The field length is set to 0, not to a default None (because of optional).
# It means I can pass 0 as a valid value and by this its presence is tracked.
# If the "length" field had not been marked as optional,
# I could not pass 0 value and it would be treated as default one
# so not serialised and no way to understand was it set or omitted.
LOGGER.info("Response10 - no text in the message: %s", response)
map = response.to_dict(include_default_values=True)
LOGGER.info(
    "text -> empty string (default), length -> 0 (not default None): %s\n", map
)

guid = Uuid(value=uuid4().bytes)
response = EchoResponse(id=guid, text="Hi:)", length=4)
# All fields are set to non defaults - no defaults are in effect
LOGGER.info("Response11 - the last message: %s", response)
map = response.to_dict(include_default_values=True)
LOGGER.info("All fields are set to non-default values: %s\n", map)
