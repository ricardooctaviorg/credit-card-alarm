import graphene
from .schema import UserType
from .models import User

class CreateUser(graphene.Mutation):
    class Arguments:
        name = graphene.String(required=True)
        email = graphene.String(required=True)
        age = graphene.Int(required=False)

    user = graphene.Field(UserType)

    def mutate(self, info, name, email, age=0):
        user = User(name=name, email=email, age=age)
        user.save()
        return CreateUser(user=user)


class UpdateUser(graphene.Mutation):
    class Arguments:
        id = graphene.String(required=True)
        name = graphene.String(required=False)
        email = graphene.String(required=False)
        age = graphene.Int(required=False)

    user = graphene.Field(UserType)

    def mutate(self, info, id, **kwargs):
        user = User.objects.get(id=id)
        for key, value in kwargs.items():
            if value is not None:
                setattr(user, key, value)
        user.save()
        return UpdateUser(user=user)


class DeleteUser(graphene.Mutation):
    class Arguments:
        id = graphene.String(required=True)

    ok = graphene.Boolean()

    def mutate(self, info, id):
        user = User.objects.get(id=id)
        user.delete()
        return DeleteUser(ok=True)