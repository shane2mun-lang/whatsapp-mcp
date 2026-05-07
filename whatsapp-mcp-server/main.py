from typing import List, Dict, Any, Optional
from mcp.server.fastmcp import FastMCP
from whatsapp import (
    list_bridges,
    search_contacts as whatsapp_search_contacts,
    list_messages as whatsapp_list_messages,
    list_chats as whatsapp_list_chats,
    get_chat as whatsapp_get_chat,
    get_direct_chat_by_contact as whatsapp_get_direct_chat_by_contact,
    get_contact_chats as whatsapp_get_contact_chats,
    get_last_interaction as whatsapp_get_last_interaction,
    get_message_context as whatsapp_get_message_context,
    send_message as whatsapp_send_message,
    send_file as whatsapp_send_file,
    send_audio_message as whatsapp_audio_voice_message,
    download_media as whatsapp_download_media
)

# Initialize FastMCP server
mcp = FastMCP("whatsapp")

@mcp.tool()
def list_accounts() -> List[str]:
    """List all configured WhatsApp accounts (bridge names).
    Use the returned names as the 'account' argument in other tools.
    """
    return list_bridges()

@mcp.tool()
def search_contacts(query: str, account: Optional[str] = None) -> List[Dict[str, Any]]:
    """Search WhatsApp contacts by name or phone number.

    Args:
        query: Search term to match against contact names or phone numbers
        account: Optional account name to search in (default: first account)
    """
    contacts = whatsapp_search_contacts(query, account=account)
    return contacts

@mcp.tool()
def list_messages(
    after: Optional[str] = None,
    before: Optional[str] = None,
    sender_phone_number: Optional[str] = None,
    chat_jid: Optional[str] = None,
    query: Optional[str] = None,
    limit: int = 20,
    page: int = 0,
    include_context: bool = True,
    context_before: int = 1,
    context_after: int = 1,
    account: Optional[str] = None
) -> List[Dict[str, Any]]:
    """Get WhatsApp messages matching specified criteria with optional context.

    Args:
        after: Optional ISO-8601 formatted string to only return messages after this date
        before: Optional ISO-8601 formatted string to only return messages before this date
        sender_phone_number: Optional phone number to filter messages by sender
        chat_jid: Optional chat JID to filter messages by chat
        query: Optional search term to filter messages by content
        limit: Maximum number of messages to return (default 20)
        page: Page number for pagination (default 0)
        include_context: Whether to include messages before and after matches (default True)
        context_before: Number of messages to include before each match (default 1)
        context_after: Number of messages to include after each match (default 1)
        account: Optional account name to query (default: first account)
    """
    messages = whatsapp_list_messages(
        after=after,
        before=before,
        sender_phone_number=sender_phone_number,
        chat_jid=chat_jid,
        query=query,
        limit=limit,
        page=page,
        include_context=include_context,
        context_before=context_before,
        context_after=context_after,
        account=account
    )
    return messages

@mcp.tool()
def list_chats(
    query: Optional[str] = None,
    limit: int = 20,
    page: int = 0,
    include_last_message: bool = True,
    sort_by: str = "last_active",
    account: Optional[str] = None
) -> List[Dict[str, Any]]:
    """Get WhatsApp chats matching specified criteria.

    Args:
        query: Optional search term to filter chats by name or JID
        limit: Maximum number of chats to return (default 20)
        page: Page number for pagination (default 0)
        include_last_message: Whether to include the last message in each chat (default True)
        sort_by: Field to sort results by, either "last_active" or "name" (default "last_active")
        account: Optional account name to query (default: first account)
    """
    chats = whatsapp_list_chats(
        query=query,
        limit=limit,
        page=page,
        include_last_message=include_last_message,
        sort_by=sort_by,
        account=account
    )
    return chats

@mcp.tool()
def get_chat(chat_jid: str, include_last_message: bool = True, account: Optional[str] = None) -> Dict[str, Any]:
    """Get WhatsApp chat metadata by JID.

    Args:
        chat_jid: The JID of the chat to retrieve
        include_last_message: Whether to include the last message (default True)
        account: Optional account name to query (default: first account)
    """
    chat = whatsapp_get_chat(chat_jid, include_last_message, account=account)
    return chat

@mcp.tool()
def get_direct_chat_by_contact(sender_phone_number: str, account: Optional[str] = None) -> Dict[str, Any]:
    """Get WhatsApp chat metadata by sender phone number.

    Args:
        sender_phone_number: The phone number to search for
        account: Optional account name to query (default: first account)
    """
    chat = whatsapp_get_direct_chat_by_contact(sender_phone_number, account=account)
    return chat

@mcp.tool()
def get_contact_chats(jid: str, limit: int = 20, page: int = 0, account: Optional[str] = None) -> List[Dict[str, Any]]:
    """Get all WhatsApp chats involving the contact.

    Args:
        jid: The contact's JID to search for
        limit: Maximum number of chats to return (default 20)
        page: Page number for pagination (default 0)
        account: Optional account name to query (default: first account)
    """
    chats = whatsapp_get_contact_chats(jid, limit, page, account=account)
    return chats

@mcp.tool()
def get_last_interaction(jid: str, account: Optional[str] = None) -> str:
    """Get most recent WhatsApp message involving the contact.

    Args:
        jid: The JID of the contact to search for
        account: Optional account name to query (default: first account)
    """
    message = whatsapp_get_last_interaction(jid, account=account)
    return message

@mcp.tool()
def get_message_context(
    message_id: str,
    before: int = 5,
    after: int = 5,
    account: Optional[str] = None
) -> Dict[str, Any]:
    """Get context around a specific WhatsApp message.

    Args:
        message_id: The ID of the message to get context for
        before: Number of messages to include before the target message (default 5)
        after: Number of messages to include after the target message (default 5)
        account: Optional account name to query (default: first account)
    """
    context = whatsapp_get_message_context(message_id, before, after, account=account)
    return context

@mcp.tool()
def send_message(
    recipient: str,
    message: str,
    account: Optional[str] = None
) -> Dict[str, Any]:
    """Send a WhatsApp message to a person or group. For group chats use the JID.

    Args:
        recipient: The recipient - either a phone number with country code but no + or other symbols,
                 or a JID (e.g., "123456789@s.whatsapp.net" or a group JID like "123456789@g.us")
        message: The message text to send
        account: Optional account name to send from (default: first account)

    Returns:
        A dictionary containing success status and a status message
    """
    if not recipient:
        return {"success": False, "message": "Recipient must be provided"}

    success, status_message = whatsapp_send_message(recipient, message, account=account)
    return {"success": success, "message": status_message}

@mcp.tool()
def send_file(recipient: str, media_path: str, account: Optional[str] = None) -> Dict[str, Any]:
    """Send a file such as a picture, raw audio, video or document via WhatsApp to the specified recipient. For group messages use the JID.

    Args:
        recipient: The recipient - either a phone number with country code but no + or other symbols,
                 or a JID (e.g., "123456789@s.whatsapp.net" or a group JID like "123456789@g.us")
        media_path: The absolute path to the media file to send (image, video, document)
        account: Optional account name to send from (default: first account)

    Returns:
        A dictionary containing success status and a status message
    """
    success, status_message = whatsapp_send_file(recipient, media_path, account=account)
    return {"success": success, "message": status_message}

@mcp.tool()
def send_audio_message(recipient: str, media_path: str, account: Optional[str] = None) -> Dict[str, Any]:
    """Send any audio file as a WhatsApp audio message to the specified recipient. For group messages use the JID. If it errors due to ffmpeg not being installed, use send_file instead.

    Args:
        recipient: The recipient - either a phone number with country code but no + or other symbols,
                 or a JID (e.g., "123456789@s.whatsapp.net" or a group JID like "123456789@g.us")
        media_path: The absolute path to the audio file to send (will be converted to Opus .ogg if it's not a .ogg file)
        account: Optional account name to send from (default: first account)

    Returns:
        A dictionary containing success status and a status message
    """
    success, status_message = whatsapp_audio_voice_message(recipient, media_path, account=account)
    return {"success": success, "message": status_message}

@mcp.tool()
def download_media(message_id: str, chat_jid: str, account: Optional[str] = None) -> Dict[str, Any]:
    """Download media and attach transcript sidecar if available.

    Args:
        message_id: The ID of the message containing the media
        chat_jid: The JID of the chat containing the message
        account: Optional account name to download from (default: first account)
    """
    import os
    import json as _json
    file_path = whatsapp_download_media(message_id, chat_jid, account=account)
    if not file_path:
        return {"success": False, "message": "Failed to download media"}
    result = {"success": True, "message": "Media downloaded successfully", "file_path": file_path}
    try:
        base, _ext = os.path.splitext(file_path)
        txt_sidecar = base + ".txt"
        json_sidecar = base + ".json"
        if os.path.exists(txt_sidecar):
            with open(txt_sidecar, "r", encoding="utf-8") as _f:
                result["transcript"] = _f.read().strip()
            result["transcript_source"] = "local-whisper-sidecar"
            if os.path.exists(json_sidecar):
                try:
                    with open(json_sidecar, "r", encoding="utf-8") as _f:
                        meta = _json.load(_f)
                    result["transcript_meta"] = meta
                except Exception:
                    pass
        else:
            result["transcript"] = None
            result["transcript_status"] = "pending_or_not_voice"
    except Exception as _e:
        result["transcript"] = None
        result["transcript_error"] = str(_e)
    return result

    result = {
        "success": True,
        "message": "Media downloaded successfully",
        "file_path": file_path
    }

    try:
        base, _ext = os.path.splitext(file_path)
        txt_sidecar = base + ".txt"
        json_sidecar = base + ".json"

        if os.path.exists(txt_sidecar):
            with open(txt_sidecar, "r", encoding="utf-8") as _f:
                transcript_text = _f.read().strip()
            result["transcript"] = transcript_text
            result["transcript_source"] = "local-whisper-sidecar"

            if os.path.exists(json_sidecar):
                try:
                    with open(json_sidecar, "r", encoding="utf-8") as _f:
                        meta = _json.load(_f)
                    result["transcript_meta"] = {
                        "language": meta.get("language"),
                        "language_probability": meta.get("language_probability"),
                        "duration_sec": meta.get("duration_sec"),
                        "model": meta.get("model"),
                        "transcribed_at": meta.get("transcribed_at"),
                    }
                except Exception:
                    pass
        else:
            result["transcript"] = None
            result["transcript_status"] = "pending_or_not_voice"
    except Exception as _e:
        result["transcript"] = None
        result["transcript_error"] = str(_e)

    return result

if __name__ == "__main__":
    # Initialize and run the server
    mcp.run(transport='stdio')