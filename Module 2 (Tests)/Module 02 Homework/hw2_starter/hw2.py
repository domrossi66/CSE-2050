###############################################################################
# Collaboration                                                               #
# -------------                                                               #
# You can collaborate with up to 3 classmates (for a total of 4 students per  #
# group). If you do so, remember not to share code directly. Discussions are  #
# fine, code sharing is not. Also note that all have to submit individually.  #
#                                                                             #
# Enter any collaborators here:                                               #
# Collaborator 1:                                                             #
# Collaborator 2:                                                             #
# Collaborator 3:                                                             #
###############################################################################

class Profile:
    """Class representing a user's profile."""
    def __init__(self, username, password, screen_name, email):
        self.username = username
        self.password = password
        self.screen_name = screen_name
        self.email = email
        
    def __str__(self):
        """ Return a string representation of the Profile."""
        return f"Profile - Username: {self.username}, Screen Name: {self.screen_name}, Email: {self.email}"
    
    def modify_profile(self, password = None, screen_name = None, email = None):
        """Allows the user to modify their profile info"""
        if password is not None:       #giving the profile a new arg will change it
            self.password = password
        if screen_name is not None:
            self.screen_name = screen_name
        if email is not None:
            self.email = email

class Activity:
    """Base class representing an activity."""
    def __init__(self, user, content):
        self.user = user
        self.content = content

    def __str__(self):
        """ Return a string representation of the Activity."""
        return f"Activity - User: {self.user}, Content: {self.content}"

class Post(Activity):
    """Class representing a user's post."""
    def __init__(self, user, content):
        """ Initialize a Post instance. """
        super().__init__(user, content)

    def __str__(self):
        """ Return a string representation of the Post. """
        return f"Post - {super().__str__()}"
    

class Message(Activity):
    """Class representing a user's message to another user."""
    def __init__(self, user, content, receiver):
        self.receiver = receiver
        """Initialize a message instance"""
        super().__init__(user, content)

    def __str__(self):
        """ Return a string representation of the Message."""
        return f"Message - {super().__str__()}, Receiver: {self.receiver}"


class User:
    """Class representing a user in the social network."""
    def __init__(self, username, password, screen_name, email): #init is the same as a profile
        self.profile = Profile(username, password, screen_name, email) #creates a new profile for the new user
        self.posts = [] #so far, the user has not posted anything or messaged anyone
        self.messages = []
        

    def create_post(self, content):
        """Create a new post for the user.
        Args:
            content (str): The content of the post.

        Returns:
            Post: The created post.

        Raises:
            ValueError: If the content of the post is empty.
        """
        if content is None or content == "":
            raise ValueError("There must be content to post") #reminds you the post must have content
        new_post = Post(self, content) #creates a new post with the content
        self.posts.append(new_post) #adds the content to the posts list
        return new_post

    def send_message(self, receiver, content):
        """Send a message from the user to the specified receiver.

        Args:
            receiver (User): The user receiving the message.
            content (str): The content of the message.

        Returns:
            Message: The created message.

        Raises:
            ValueError: If the receiver ID or message content is empty.
        """
        if not receiver or not content:
            raise ValueError("Must input a user or content")
        new_message = Message(self, content, receiver)
        self.messages.append(new_message)
        return new_message

    def __str__(self):
        """ Return a string representation of the User."""
        return f"User - {self.profile}"

# Example usage:
if __name__ == "__main__":
    user1 = User("user1", "password1", "User One", "user1@example.com")
    user2 = User("user2", "password2", "User Two", "user2@example.com")

    post1 = user1.create_post("This is my first post!")
    message1 = user2.send_message(user1, "Hi User One! How are you?")
    print(post1)
    print(message1)
    user1.profile.modify_profile(email="User1_1@uconn.edu")
    print(user1)
    print(user2)

