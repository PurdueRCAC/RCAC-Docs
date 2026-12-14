---
tags:
  - Geddes
  - Purdue GenAI Studio
authors:
  - shar1025
search:
  boost: 1
---

# Connect Your Own Tools with Tether

Only RCAC administrators can register an [MCP Integration](mcp-integration.md), but you can use
your own MCP servers in GenAI Studio through [Tether](https://github.com/open-webui/tether), a
desktop app from the Open WebUI project. Tether runs on your computer, signs in to GenAI Studio
with your account, and makes the MCP servers you add available in your chats. No administrator
access is required.

GenAI Studio no longer provides **External Tool Servers** or custom connections in your account
**Settings**. Use Tether to connect a personal tool instead.

## Choose Tether or an MCP Integration

| Consideration | Tether | [MCP Integration](mcp-integration.md) |
|---|---|---|
| Who sets it up | You, in the Tether app | An RCAC administrator |
| Where the MCP server runs | Your computer, or a URL your computer can reach | A remotely reachable `https://` endpoint |
| Who can use it | Only your account | Users and groups RCAC grants access to |
| Supported MCP transports | Local command (`stdio`) and Streamable HTTP | Streamable HTTP |
| Supported authentication | None or a bearer key | None, a bearer token, or OAuth 2.1 |
| Available when your computer is off | No | Yes |

Use Tether to try out an MCP server, to use a tool that only you need, or to reach something that
exists only on your computer. If a tool is meant for a group, needs to be available all the time,
or requires OAuth, [request an MCP Integration](mcp-integration.md#request-an-mcp-integration)
instead.

!!! warning "Only connect trusted servers"
    An MCP server receives tool arguments generated from your conversation and may return
    untrusted content or perform external actions. A local command runs with your account's
    permissions on your computer. Run only MCP servers whose code and publisher you trust.
    GenAI Studio's [data authorization](index.md) does not extend to your MCP server or to any
    remote service it calls. Do not send restricted data through a personal tool. Do not send
    sensitive data (L2) unless the destination service is authorized to receive it.

## How Tether Works

Tether opens an outgoing connection from your computer to GenAI Studio, so you do not need to open
a network port. When the model calls one of your tools, GenAI Studio sends the request to Tether.
Tether runs the local MCP command, or contacts the MCP server's URL from your computer, and returns
the result to the conversation. As a result:

* Your tools work only while Tether is running and signed in to GenAI Studio.
* A URL such as `http://127.0.0.1:8000/mcp` refers to your own computer, not to GenAI Studio.
* Keys and environment variables you enter stay on your computer. Tool results are sent to
  GenAI Studio.

## Prerequisites

* A Purdue account that can sign in to [GenAI Studio](index.md#get-started).
* A macOS, Windows, or Linux computer where you can install applications.
* The command or URL for the MCP server you want to connect. This page uses the
  [`mcp-server-time`](https://github.com/modelcontextprotocol/servers/tree/main/src/time)
  reference server as an example. It is run with `uvx` from
  [uv](https://docs.astral.sh/uv/getting-started/installation/).

## Install Tether and Sign In

1. Download the installer for your operating system from the
   [Tether releases page](https://github.com/open-webui/tether/releases). For macOS, choose the
   Apple Silicon or Intel `.dmg`. For Windows, choose the x64 or ARM64 `.exe`. For Linux, choose
   a `.deb` package or AppImage.
2. Install and open Tether.
3. Enter `https://genai.rcac.purdue.edu` as the Open WebUI address.
4. When the GenAI Studio sign-in page opens, sign in with your Purdue account as described in
   [Get Started](index.md#get-started).

Keep Tether running while you use your tools.

## Add an MCP Server

Open **Settings > Integrations > Tools** in Tether and select the add button. In **Add tool
server**, set **Type** to **MCP**, choose a **Transport**, and turn on **Enabled**.

### Run a Local MCP Command

Most MCP servers run as a local command. Set **Transport** to **Local command (stdio)** and
complete the fields:

| Field | Example |
|---|---|
| **Name** | `mcp-time` |
| **Executable** | `/Users/<username>/.local/bin/uvx` |
| **Arguments** | `["mcp-server-time", "--local-timezone=America/Indiana/Indianapolis"]` |
| **Working directory** | Leave empty to use your home directory. |
| **Environment** | Leave empty, or enter a JSON object such as `{"API_TOKEN": "<token>"}`. |

Tether runs the executable directly, without a shell:

* Enter the full path to the executable. Run `which uvx` on macOS or Linux, or `where uvx` on
  Windows, to find it. `~`, shell variables, and pipes are not expanded.
* Enter **Arguments** as a JSON array, with each argument as a separate string.
* Add any credentials or variables the server needs to **Environment**. Tether passes only basic
  system environment variables to the command.

If the MCP server is downloaded on first use, run it once in a terminal before adding it so that
Tether does not time out while the download finishes:

```bash
uvx mcp-server-time --help
```

### Connect an MCP Server by URL

To use an MCP server that is already running at a URL, set **Transport** to **Streamable HTTP**:

| Field | Example |
|---|---|
| **Name** | A short name for the server |
| **URL** | The exact MCP endpoint, such as `https://example.org/mcp` |
| **Key** | The server's bearer token, or leave empty if it does not require one |

Enter the endpoint exactly, including any required trailing slash. Tether rejects redirects,
alternate paths, and query strings. Legacy SSE endpoints and OAuth sign-in are not supported.

## Enable the Server in a Chat

Adding a server in Tether does not enable it. Enable it in each chat where you want to use it:

1. Start a new chat with a vLLM-served model from [Hosted Models](models.md), such as
   `gemma4:26b-a4b`.
2. Select the **Integrations** icon in the message input area.
3. Open **Tools** and enable your server.
4. Ask for an operation that clearly requires the tool, such as `What time is it in Tokyo?`
5. Expand the tool-call details in the response to review the arguments and result. Tools
   provided by Tether appear with a generated name that begins with `tether_`.

## Troubleshooting

| Symptom | What to check |
|---|---|
| Model answers without calling the tool | Enable the server from the chat's **Integrations** menu. Adding it in Tether is not enough. |
| Response contains a JSON tool call instead of a result | Select a vLLM-served model from [Hosted Models](models.md). Some Ollama-served models, such as DeepSeek-R1, print the tool call as text instead of running it. |
| Server does not appear in the chat's **Tools** list | Confirm that Tether is running and signed in to `https://genai.rcac.purdue.edu`, and that the server is **Enabled** in Tether. Then reload GenAI Studio. |
| Local command does not start | Use the full path to the executable and enter **Arguments** as a JSON array. Add required variables to **Environment**. |
| Local command times out the first time | Run the command once in a terminal so that its packages finish downloading, and then try again. |
| URL is rejected | Enter the exact Streamable HTTP endpoint without redirects or query strings. |
| MCP server supports only SSE or requires OAuth | Tether cannot connect it. Ask the server's maintainer for a Streamable HTTP endpoint, or [request an MCP Integration](mcp-integration.md#request-an-mcp-integration). |
| Tool stops working later | Open Tether and sign in again. Tools are available only while Tether is running. |

## Secure Your Tools

* Review what each tool does. For a tool that writes files, sends messages, or changes data, first
  ask the model to show the proposed change without executing it.
* Do not put tokens or passwords in a prompt. Enter them in the server's **Key** or
  **Environment** field.
* Turn off **Enabled** in Tether for servers you are not using.
* Quit Tether when you do not need your tools.

[Back to Purdue GenAI Studio](index.md)
