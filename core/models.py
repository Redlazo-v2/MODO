import datetime
from sqlalchemy import String, Text, DateTime, ForeignKey, JSON, Integer, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from core.database import Base


class Client(Base):
    __tablename__ = "clientes"

    client_id: Mapped[str] = mapped_column(String(100), primary_key=True)
    nombre: Mapped[str] = mapped_column(String(255))
    system_prompt: Mapped[str] = mapped_column(Text, default="")
    modelo: Mapped[str] = mapped_column(String(100), default="openai/gpt-6-luna")
    tools_config: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    metadata_extra: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime.datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now())

    usuarios: Mapped[list["User"]] = relationship(back_populates="cliente", cascade="all, delete-orphan")
    conversaciones: Mapped[list["Conversation"]] = relationship(back_populates="cliente", cascade="all, delete-orphan")


class User(Base):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[str] = mapped_column(String(100), index=True)
    client_id: Mapped[str] = mapped_column(ForeignKey("clientes.client_id"), index=True)
    nombre: Mapped[str | None] = mapped_column(String(255), nullable=True)
    metadata_extra: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, server_default=func.now())

    cliente: Mapped["Client"] = relationship(back_populates="usuarios")
    conversaciones: Mapped[list["Conversation"]] = relationship(back_populates="usuario", cascade="all, delete-orphan")


class Conversation(Base):
    __tablename__ = "conversaciones"

    conversacion_id: Mapped[str] = mapped_column(String(200), primary_key=True)
    client_id: Mapped[str] = mapped_column(ForeignKey("clientes.client_id"), index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), index=True)
    status: Mapped[str] = mapped_column(String(50), default="active")
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime.datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now())

    cliente: Mapped["Client"] = relationship(back_populates="conversaciones")
    usuario: Mapped["User"] = relationship(back_populates="conversaciones")
    mensajes: Mapped[list["Message"]] = relationship(back_populates="conversacion", cascade="all, delete-orphan", order_by="Message.timestamp")


class Message(Base):
    __tablename__ = "mensajes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    conversacion_id: Mapped[str] = mapped_column(ForeignKey("conversaciones.conversacion_id"), index=True)
    role: Mapped[str] = mapped_column(String(50))
    content: Mapped[str | None] = mapped_column(Text, nullable=True)
    tool_name: Mapped[str | None] = mapped_column(String(100), nullable=True)
    tool_call_id: Mapped[str | None] = mapped_column(String(200), nullable=True)
    tool_args: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    tool_result: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    tokens_used: Mapped[int | None] = mapped_column(Integer, nullable=True)
    timestamp: Mapped[datetime.datetime] = mapped_column(DateTime, server_default=func.now())

    conversacion: Mapped["Conversation"] = relationship(back_populates="mensajes")
