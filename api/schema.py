import graphene
from graphene_mongo import MongoengineObjectType
from .models import User
from .queries import Query
from .mutations import CreateUser, UpdateUser, DeleteUser

class UserType(MongoengineObjectType):
    class Meta:
        model = User

class Mutation(graphene.ObjectType):
    create_user = CreateUser.Field()
    update_user = UpdateUser.Field()
    delete_user = DeleteUser.Field()

schema = graphene.Schema(query=Query, mutation=Mutation)