import graphene
from .schema import UserType
from .models import User

class Query(graphene.ObjectType):
    all_users = graphene.List(UserType)
    user_by_id = graphene.Field(UserType, id=graphene.String(required=True))

    def resolve_all_users(root, info):
        return list(User.objects.all())

    def resolve_user_by_id(root, info, id):
        return User.objects.get(id=id)