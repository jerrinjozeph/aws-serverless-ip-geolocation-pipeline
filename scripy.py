import json,boto3,requests

aws_region = 'ap-south-1'
destbucket = 'destination.hazeljuan.online'
secret_name = 'ipgeolocation'

def get_token():
  smclient = boto3.client('secretsmanager',region_name=aws_region)
  response = smclient.get_secret_value(SecretId=secret_name)
  secret = json.loads(response["SecretString"])
  return secret['api_token']

def get_country(ip):
  api_token = get_token()
  response = requests.get(url=f'https://api.ipgeolocation.io/v3/ipgeo?apiKey={api_token}&ip={ip}')
  country = response.json()['location']['country_name']
  return country

def lambda_handler(event, context):
  for record in event['Records']:
    srcbucket = record['s3']['bucket']['name']
    srcobj    = record['s3']['object']['key']
    localFilePath = f'/tmp/{srcobj}'

    s3Client = boto3.client('s3',region_name=aws_region)

    s3Client.download_file(srcbucket,srcobj,localFilePath)

    file = open(localFilePath,'r')
    data = json.load(file)
    file.close()

    remoteIp = data['ip']

    country = get_country(remoteIp)

    data['Country'] = country

    fileObj = open(localFilePath,'w')
    json.dump(data,fileObj,indent=2)
    fileObj.close()

    s3Client.upload_file(localFilePath,destbucket,f'{srcobj}')
