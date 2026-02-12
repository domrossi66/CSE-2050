import unittest
from hw2 import Profile, Activity, Post, Message, User

class TestProfile(unittest.TestCase):
    """Test cases for the Profile class."""
    def setUp(self):
        """Makes a new profile to modify"""
        self.profile = Profile("username123", "Password", "New User", "user@gmail.com")

    def test_modify_profile(self): 
        """Tests if all modifications go through properly"""
        self.profile.modify_profile("P@ssw0rd", "Modified User", "user@uconn.edu")
        #following check that the updated profile args match what we wanted it to say
        self.assertEqual(self.profile.password, "P@ssw0rd")
        self.assertEqual(self.profile.screen_name, "Modified User")  
        self.assertEqual(self.profile.email, "user@uconn.edu") 
    

class TestActivity(unittest.TestCase):
    """Test cases for the Activity class."""
    def test_activity_str(self):
        """Tests if __str__ in Activity class runs as intended"""
        activity = Activity("User1", "A video")
        self.assertEqual(str(activity), "Activity - User: User1, Content: A video")

class TestPost(unittest.TestCase):
    """Test cases for the Post class."""
    def test_post_str(self):
        """Tests if __str __ in Post class runs as intended"""
        post1 = Post("User2", "An image")
        self.assertEqual(str(post1), "Post - Activity - User: User2, Content: An image")
        

class TestMessage(unittest.TestCase):
    """Test cases for the Message class."""
    def test_msg_str(self):
        """Tests if __str__ in Message class runs as intended"""
        message = Message("User3", "A gif", "User2")
        self.assertEqual(str(message), "Message - Activity - User: User3, Content: A gif, Receiver: User2")

class TestUser(unittest.TestCase):
    """Test cases for the User class."""
    def setUp(self):
        self.user = User("user1", "password1", "User One", "user1@example.com") #the sender
        self.other_user = User("user2", "password2", "User Two", "user2@example.com") #the reciever

    def test_create_post(self):
        """Test creating a post for a user."""
        post = self.user.create_post("Test Post Content")
        # Check if the post is added to the user's posts list
        self.assertIn(post, self.user.posts)
        # Check if the user is correct
        self.assertEqual(post.user, self.user)
        # Check if the content of the post is correct
        self.assertEqual(post.content, "Test Post Content")
        #checks that a post with empty content raises a ValueError
        with self.assertRaises(ValueError) as test:
            self.user.create_post("")
        self.assertEqual(str(test.exception), "There must be content to post")
 
    def test_send_message(self):
        message = self.user.send_message(self.other_user, "A post")
        #check that the message is in the user's message list
        self.assertIn(message, self.other_user.messages)
        #check if the reciver is correct
        self.assertEqual(self.other_user, message.receiver)
        #check if the content of the message is correct
        self.assertEqual(message.content, "A post")
        #check if a valueError is raised



if __name__ == "__main__":
    unittest.main()

