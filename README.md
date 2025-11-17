# AWS Lambda com Terraform e Python 3.13

Este projeto contém a infraestrutura como código (IaC) usando Terraform para criar uma função AWS Lambda com Python 3.13, incluindo API Gateway opcional.

## 📁 Estrutura do Projeto

```
api-lambda-test/
├── lambda/
│   ├── lambda_function.py    # Código da função Lambda
│   └── requirements.txt       # Dependências Python
├── terraform/
│   ├── modules/
│   │   ├── lambda/           # Módulo Lambda
│   │   │   ├── main.tf
│   │   │   ├── variables.tf
│   │   │   └── outputs.tf
│   │   └── api-gateway/      # Módulo API Gateway
│   │       ├── main.tf
│   │       ├── variables.tf
│   │       └── outputs.tf
│   ├── main.tf               # Configuração principal
│   ├── variables.tf          # Variáveis
│   ├── outputs.tf            # Outputs
│   └── terraform.tfvars.example
├── .gitignore
└── README.md
```

## 🚀 Pré-requisitos

- [Terraform](https://www.terraform.io/downloads.html) >= 1.0
- [AWS CLI](https://aws.amazon.com/cli/) configurado com credenciais válidas
- Python 3.13 (para desenvolvimento local)
- Conta AWS com permissões adequadas

## ⚙️ Configuração

### 1. Configurar credenciais AWS

```bash
aws configure
```

Insira suas credenciais:
- AWS Access Key ID
- AWS Secret Access Key
- Default region name (ex: us-east-1 ou sa-east-1)
- Default output format (json)

### 2. Configurar variáveis do Terraform

```bash
cd terraform
cp terraform.tfvars.example terraform.tfvars
```

Edite o arquivo `terraform.tfvars` com suas configurações:

```hcl
aws_region           = "us-east-1"
project_name         = "api-lambda-test"
environment          = "dev"
lambda_function_name = "api-lambda-test-function"
lambda_timeout       = 30
lambda_memory_size   = 256
create_api_gateway   = true
```

## 🔧 Deploy

### 1. Inicializar Terraform

```bash
cd terraform
terraform init
```

### 2. Visualizar o plano de execução

```bash
terraform plan
```

### 3. Aplicar a infraestrutura

```bash
terraform apply
```

Digite `yes` quando solicitado para confirmar.

### 4. Obter a URL do API Gateway

Após o deploy, o Terraform exibirá a URL do API Gateway:

```bash
terraform output api_gateway_url
```

## 🧪 Testar a Lambda

### Via API Gateway (se habilitado)

```bash
# GET request
curl https://sua-api-id.execute-api.us-east-1.amazonaws.com/dev/

# POST request
curl -X POST https://sua-api-id.execute-api.us-east-1.amazonaws.com/dev/ \
  -H "Content-Type: application/json" \
  -d '{"key": "value"}'
```

### Via AWS CLI

```bash
aws lambda invoke \
  --function-name api-lambda-test-function \
  --payload '{"key": "value"}' \
  response.json

cat response.json
```

## 📊 Monitoramento

### Visualizar logs no CloudWatch

```bash
aws logs tail /aws/lambda/api-lambda-test-function --follow
```

### Acessar métricas no Console AWS

1. Acesse o [Console AWS Lambda](https://console.aws.amazon.com/lambda/)
2. Selecione sua função
3. Clique na aba "Monitor" para ver métricas e logs

## 🔄 Atualizar a Lambda

### 1. Modificar o código

Edite o arquivo `lambda/lambda_function.py` com suas alterações.

### 2. Aplicar mudanças

```bash
cd terraform
terraform apply
```

O Terraform detectará mudanças no código e atualizará a Lambda automaticamente.

## 🧹 Destruir a infraestrutura

Para remover todos os recursos criados:

```bash
cd terraform
terraform destroy
```

Digite `yes` quando solicitado para confirmar.

## 📝 Recursos Criados

Este Terraform cria os seguintes recursos AWS usando módulos:

### **Módulo Lambda:**
- ✅ **Lambda Function** com Python 3.13
- ✅ **IAM Role** com permissões necessárias
- ✅ **CloudWatch Log Group** para logs da Lambda
- ✅ **IAM Policy Attachments** para CloudWatch Logs

### **Módulo API Gateway (opcional):**
- ✅ **API Gateway REST API**
- ✅ **API Gateway Resources e Methods**
- ✅ **API Gateway Integration** com Lambda
- ✅ **API Gateway Deployment e Stage**
- ✅ **Lambda Permission** para API Gateway
- ✅ **CloudWatch Log Group** para API Gateway logs
- ✅ **CORS Configuration** (opcional)

## 🏗️ Arquitetura Modular

O projeto utiliza módulos Terraform para melhor organização e reutilização:

### **Módulo Lambda** (`modules/lambda`)
Responsável por:
- Criação da função Lambda
- Configuração de IAM Role e políticas
- CloudWatch Log Group
- Empacotamento do código (ZIP)
- Suporte a VPC (opcional)

### **Módulo API Gateway** (`modules/api-gateway`)
Responsável por:
- API Gateway REST API completa
- Integração com Lambda via proxy
- Stage e deployment
- Logs de acesso (opcional)
- X-Ray tracing (opcional)
- Configuração CORS (opcional)

### **Vantagens da arquitetura modular:**
- 🔄 **Reutilização**: Módulos podem ser usados em outros projetos
- 📦 **Organização**: Código separado por responsabilidade
- 🧪 **Testabilidade**: Fácil testar módulos individualmente
- 🔧 **Manutenção**: Mudanças isoladas em cada módulo
- 📖 **Legibilidade**: Código mais limpo e compreensível

## 🛠️ Personalização

### Adicionar dependências Python

Edite `lambda/requirements.txt`:

```txt
requests==2.31.0
boto3==1.34.0
```

### Adicionar variáveis de ambiente

Edite `terraform/terraform.tfvars`:

```hcl
lambda_environment_variables = {
  ENVIRONMENT = "dev"
  API_KEY     = "sua-chave-api"
  DATABASE_URL = "sua-url"
}
```

### Desabilitar API Gateway

Edite `terraform/terraform.tfvars`:

```hcl
create_api_gateway = false
```

## 📚 Recursos Adicionais

- [Documentação Terraform AWS Provider](https://registry.terraform.io/providers/hashicorp/aws/latest/docs)
- [Documentação AWS Lambda](https://docs.aws.amazon.com/lambda/)
- [Documentação API Gateway](https://docs.aws.amazon.com/apigateway/)
- [Python 3.13 Runtime](https://docs.aws.amazon.com/lambda/latest/dg/lambda-python.html)

## 🤝 Contribuindo

Sinta-se à vontade para contribuir com melhorias!

## 📄 Licença

Este projeto é de código aberto e está disponível sob a [Licença MIT](LICENSE).
