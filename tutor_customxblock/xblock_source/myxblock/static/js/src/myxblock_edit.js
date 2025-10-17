function MyXBlockEdit(runtime, element) {
    $(element).find('.save-button').bind('click', function() {
        var handlerUrl = runtime.handlerUrl(element, 'studio_submit');
        var data = {
            chatbot_url: $(element).find('#chatbot_url').val(),
            chatbot_knowledge_base_id: $(element).find('#chatbot_knowledge_base_id').val(),
            chatbot_instructions: $(element).find('#chatbot_instructions').val()
        };
        runtime.notify('save', {state: 'start'});
        $.post(handlerUrl, JSON.stringify(data)).done(function(response) {
            runtime.notify('save', {state: 'end'});
        });
    });
}
