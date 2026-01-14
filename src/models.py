from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, ForeignKey, Text, DateTime, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime

db = SQLAlchemy()


class User(db.Model):
    __tablename__ = "usuario"

    id_usuario: Mapped[int] = mapped_column(Integer, primary_key=True)
    nombre_usuario: Mapped[str] = mapped_column(
        String(50), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(
        String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(120), nullable=False)
    fecha_creacion: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow
    )

    publicaciones = relationship("Publicacion", back_populates="usuario")
    comentarios = relationship("Comentario", back_populates="usuario")
    likes = relationship("Like", back_populates="usuario")
    seguimientos = relationship("Seguimiento", back_populates="usuario")

    def serialize(self):
        return {
            "id_usuario": self.id_usuario,
            "nombre_usuario": self.nombre_usuario,
            "email": self.email
        }


class Publicacion(db.Model):
    __tablename__ = "publicacion"

    id_publicacion: Mapped[int] = mapped_column(Integer, primary_key=True)
    imagen_url: Mapped[str] = mapped_column(String(255), nullable=False)
    descripcion: Mapped[str] = mapped_column(String(305))
    fecha_publicacion: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow
    )

    id_usuario: Mapped[int] = mapped_column(
        ForeignKey("usuario.id_usuario"), nullable=False
    )

    usuario = relationship("User", back_populates="publicaciones")
    comentarios = relationship("Comentario", back_populates="publicacion")
    likes = relationship("Like", back_populates="publicacion")


class Comentario(db.Model):
    __tablename__ = "comentario"

    id_comentario: Mapped[int] = mapped_column(Integer, primary_key=True)
    texto: Mapped[str] = mapped_column(String(300), nullable=False)
    fecha_comentario: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow
    )

    id_usuario: Mapped[int] = mapped_column(
        ForeignKey("usuario.id_usuario"), nullable=False
    )
    id_publicacion: Mapped[int] = mapped_column(
        ForeignKey("publicacion.id_publicacion"), nullable=False
    )

    usuario = relationship("User", back_populates="comentarios")
    publicacion = relationship("Publicacion", back_populates="comentarios")


class Like(db.Model):
    __tablename__ = "like"

    id_usuario: Mapped[int] = mapped_column(
        Integer, ForeignKey("usuario.id_usuario"), primary_key=True
    )
    id_publicacion: Mapped[int] = mapped_column(
        ForeignKey("publicacion.id_publicacion"), primary_key=True
    )
    fecha_like: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow
    )

    usuario = relationship("User", back_populates="likes")
    publicacion = relationship("Publicacion", back_populates="likes")


class Seguimiento(db.Model):
    __tablename__ = "seguimiento"

    id_seguidor: Mapped[int] = mapped_column(
        Integer, ForeignKey("usuario.id_usuario"), primary_key=True
    )
    id_seguido: Mapped[int] = mapped_column(
        ForeignKey("usuario.id_usuario"), primary_key=True
    )
    fecha_seguimiento: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow
    )

    usuario = relationship("User", back_populates="seguimientos")
