import json
import logging

# Configurar logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)


def lambda_handler(event, context):
    """
    Função Lambda básica para processamento de eventos.
    
    Args:
        event: Dados do evento que acionou a Lambda
        context: Informações sobre o contexto de execução
    
    Returns:
        dict: Resposta HTTP com status code e body
    """
    
    logger.info(f"Evento recebido: {json.dumps(event)}")
    
    try:
        # Processar o evento
        http_method = event.get('httpMethod', 'UNKNOWN')
        path = event.get('path', '/')
        
        # Corpo da requisição (se houver)
        body = event.get('body')
        if body:
            body_data = json.loads(body) if isinstance(body, str) else body
        else:
            body_data = {}
        
        # Lógica de negócio aqui
        response_message = {
            'message': 'Adelaide lindona'
        }
        
        logger.info(f"Resposta: {json.dumps(response_message)}")
        
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps(response_message)
        }
        
    except Exception as e:
        logger.error(f"Erro ao processar evento: {str(e)}", exc_info=True)
        
        return {
            'statusCode': 500,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'error': 'Internal server error',
                'message': str(e)
            })
        }
# Teste de mudança no código
