def generate_prompt(topic, content_type, tone, length):

    if content_type == "Blog Post":

        prompt = f"""
        You are a professional blog writer.

        Write a blog post about: {topic}

        Tone: {tone}
        Length: {length}

        Requirements:
        - Create an engaging title.
        - Write an introduction.
        - Explain the topic clearly.
        - Use appropriate headings.
        - Include relevant examples.
        - Write a meaningful conclusion.
        - Avoid unnecessary repetition.
        """

    elif content_type == "Social Media Caption":

        prompt = f"""
        You are a creative social media content writer.

        Create a social media caption about: {topic}

        Tone: {tone}
        Length: {length}

        Requirements:
        - Start with an engaging hook.
        - Keep the content interesting.
        - Use simple and engaging language.
        - Include relevant hashtags.
        - Avoid unnecessary explanations.
        """

    else:
        raise ValueError("Unsupported content type")

    return prompt