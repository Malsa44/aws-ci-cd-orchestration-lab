
def main():
    print("Hello from AWS CI/CD Lab!")
    print("Application build successful. Hi Ra Nanna Vachi MG ley bidda")


def lambda_handler(event, context):
    main()

    return {
        "statusCode": 200,
        "body": "AWS CI/CD Lambda deployment successful aite velli!"
    }


if __name__ == "__main__":
    main()
