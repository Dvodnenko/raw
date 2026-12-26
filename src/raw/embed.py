from duckdb import DuckDBPyConnection
from fastembed import TextEmbedding


def embed_session(tags: list[str] | None, description: str | None) -> list[float] | None:
    if not description and not tags:
        return None
    
    _model = TextEmbedding(model_name="BAAI/bge-small-en-v1.5")
    
    tag_str = f"[{', '.join(tags)}] " if tags else ""
    text = f"{tag_str}{description or ''}".strip()
    return next(_model.embed([text])).tolist()


def register_embed_function(conn: DuckDBPyConnection):
    conn.create_function(
        "embed_session",
        embed_session,
        ["VARCHAR[]", "VARCHAR"],
        "FLOAT[384]",
        null_handling="special",
    )
