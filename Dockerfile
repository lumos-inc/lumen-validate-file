FROM public.ecr.aws/lambda/python:3.14

COPY src/ ${LAMBDA_TASK_ROOT}

CMD ["handler.handler"]