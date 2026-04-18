import grpc


class UserRecommendStub(object):
    def __init__(self, channel):
        self.user_recommend = channel.unary_unary(
            "/UserRecommend/user_recommend",
            request_serializer=lambda request: request,
            response_deserializer=lambda response: response,
        )


class UserRecommendServicer(object):
    def user_recommend(self, request, context):
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details("Method not implemented!")
        raise NotImplementedError("Method not implemented!")


def add_UserRecommendServicer_to_server(servicer, server):
    rpc_method_handlers = {
        "user_recommend": grpc.unary_unary_rpc_method_handler(
            servicer.user_recommend,
            request_deserializer=lambda request: request,
            response_serializer=lambda response: response,
        ),
    }
    generic_handler = grpc.method_handlers_generic_handler("UserRecommend", rpc_method_handlers)
    server.add_generic_rpc_handlers((generic_handler,))
