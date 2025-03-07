from __future__ import annotations

from tortoise.models import Model
from tortoise import fields


class Comment(Model):
    id = fields.IntField(primary_key=True)
    author = fields.TextField()
    comment_body = fields.TextField()
    parent = fields.ForeignKeyField("models.Comment", null=True)
    post_path = fields.TextField()
    date = fields.DatetimeField(auto_now_add=True)


TORTOISE_ORM = {
    "connections": {"default": "sqlite://comments.db"},
    "apps": {
        "models": {
            "models": ["blog_comments", "aerich.models"],
            "default_connection": "default",
        }
    },
}
