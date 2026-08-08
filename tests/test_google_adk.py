def test_google_adk():

    try:
        import google.adk

        print("✅ Google ADK Installed Successfully")

    except Exception as e:

        print(e)


if __name__ == "__main__":
    test_google_adk()