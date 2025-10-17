"""TO-DO: Write a description of what this XBlock is."""

from importlib.resources import files

from web_fragments.fragment import Fragment
from xblock.core import XBlock
from xblock.fields import Integer, Scope, String  # Add String


class MyXBlock(XBlock):
    """
    TO-DO: document what your XBlock does.
    """

    # Fields are defined on the class.  You can access them in your code as
    # self.<fieldname>.

    # TO-DO: delete count, and define your own fields.
    count = Integer(
        default=0, scope=Scope.user_state,
        help="A simple counter, to show something happening",
    )

    chatbot_url = String(
        display_name="Chatbot URL",
        default="https://experimental-chat-app-pied.vercel.app/chat-only?chatInterface=standard",
        scope=Scope.content,
        help="The URL of the chatbot application."
    )
    chatbot_knowledge_base_id = String(
        display_name="Knowledge Base ID",
        default="",
        scope=Scope.content,
        help="Identifier for the chatbot's knowledge base."
    )
    chatbot_instructions = String(
        display_name="Chatbot Instructions",
        default="You are a helpful assistant.",
        scope=Scope.content,
        help="Initial instructions or system prompt for the chatbot.",
        multiline_editor=True,  # For a larger text area in Studio
    )

    def resource_string(self, path):
        """Handy helper for getting resources from our kit."""
        return files(__package__).joinpath(path).read_text(encoding="utf-8")

    # TO-DO: change this view to display your data your own way.
    def student_view(self, context=None):
        """
        The primary view of the MyXBlock, shown to students
        when viewing courses.
        """
        html = self.resource_string("static/html/myxblock.html")
        # Pass self to format to access self.chatbot_url
        frag = Fragment(html.format(self=self))
        frag.add_css(self.resource_string("static/css/myxblock.css"))
        frag.add_javascript(self.resource_string("static/js/src/myxblock.js"))
        # Pass configurations to JS if your JS needs them directly
        # frag.initialize_js('MyXBlock', json_args={
        #     'chatbot_url': self.chatbot_url,
        #     'knowledge_base_id': self.chatbot_knowledge_base_id,
        #     'instructions': self.chatbot_instructions
        # })
        frag.initialize_js('MyXBlock')
        return frag

    def studio_view(self, context=None):
        """
        The view for editing the XBlock in Studio.
        """
        html_str = self.resource_string("static/html/myxblock_edit.html")
        # The fields dictionary is used by the XBlock SDK to render the editing UI
        # We pass the current values of our fields to the template.
        frag = Fragment(html_str.format(
            chatbot_url=self.chatbot_url,
            chatbot_knowledge_base_id=self.chatbot_knowledge_base_id,
            chatbot_instructions=self.chatbot_instructions
        ))
        # Add JavaScript for handling the save operation in Studio
        frag.add_javascript(self.resource_string("static/js/src/myxblock_edit.js"))
        frag.initialize_js('MyXBlockEdit')
        return frag

    # TO-DO: change this handler to perform your own actions.  You may need more
    # than one handler, or you may not need any handlers at all.
    @XBlock.json_handler
    def increment_count(self, data, suffix=''):
        """
        An example handler, which increments the data.
        """
        # Just to show data coming in...
        assert data['hello'] == 'world'

        self.count += 1
        return {"count": self.count}

    # TO-DO: change this to create the scenarios you'd like to see in the
    # workbench while developing your XBlock.
    @staticmethod
    def workbench_scenarios():
        """A canned scenario for display in the workbench."""
        return [
            ("MyXBlock",
             """<myxblock/>
             """),
            ("Multiple MyXBlock",
             """<vertical_demo>
                <myxblock/>
                <myxblock/>
                <myxblock/>
                </vertical_demo>
             """),
        ]
