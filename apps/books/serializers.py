from rest_framework import serializers
from . models import *



class BookSerializer(serializers.ModelSerializer):
    author = serializers.SerializerMethodField()
    genres = serializers.SerializerMethodField()

    class Meta:
        model = Book
        fields = [
            'id',
            'book_title',
            'author',
            'genres',
            'ISBN',
            'total_copies',
            'available_copies'
        ]

    def get_author(self, obj):
        if obj.author_fk:
            return {
                "id": obj.author_fk.id,
                "name": obj.author_fk.name   # change field name based on your Author model
            }
        return None

    def get_genres(self, obj):
        return [
            {
                "id": genre.id,
                "name": genre.name   # change field name based on your Genres model
            }
            for genre in obj.genres_fk.all()
        ]



class CreateBookSerializer(serializers.ModelSerializer):
    author_fk = serializers.IntegerField(write_only=True)
    genres_fk = serializers.ListField(
        write_only=True,
        child=serializers.IntegerField()
    )

    class Meta:
        model = Book
        fields = [
            "id", "book_title", "author_fk", "genres_fk",
            "ISBN", "available_copies", "total_copies",
        ]

    def create(self, validated_data):
        author_id = validated_data.pop("author_fk")
        genres_ids = validated_data.pop("genres_fk")

        book = Book.objects.create(
            author_fk_id=author_id,
            **validated_data
        )

        book.genres_fk.set(genres_ids)
        return book
    



class UpdateBookSerializer(serializers.ModelSerializer):

    class Meta:
        model=Book
        fields="__all__"