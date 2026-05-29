"""Adaptadores del proyecto.

Este paquete contiene implementaciones de adaptadores que cumplen los
contratos definidos en `src.ports` para sistemas externos:

- RabbitMQAdapter: conexión y operaciones con RabbitMQ
- KafkaAdapter: conexión y operaciones con Apache Kafka
- RedisAdapter: conexión y operaciones con Redis
- ElasticsearchAdapter: conexión y operaciones con Elasticsearch
- AwsClientFactory: fábrica de clientes boto3 para AWS
"""

from src.adapters.rabbitmq_adapter import RabbitMQAdapter
from src.adapters.kafka_adapter import KafkaAdapter
from src.adapters.redis_adapter import RedisAdapter
from src.adapters.elasticsearch_adapter import ElasticsearchAdapter
from src.adapters.aws_client_factory import AwsClientFactory

__all__ = [
    "RabbitMQAdapter",
    "KafkaAdapter",
    "RedisAdapter",
    "ElasticsearchAdapter",
    "AwsClientFactory",
]
