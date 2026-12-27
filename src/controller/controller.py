import src.model.preprocessing as pp
import src.model.content_moderator as cm
import src.model.post_validator as pv
import src.util.helpers as h
import src.model.post_transformation as pt


def process_single_post(text):
    """
    Preprocess a single post and extract tokens
    Returns structured result with success/error handling
    """
    is_valid, error = h.validate_text_input(text)
    if not is_valid:
        return {
            'success': False,
            'error': error,
            'data': None
        }
    
    try:
        result = pp.tokenize_post(text)
        result['processed_at'] = h.get_timestamp()
        result['stats'] = h.calculate_stats(result)
        
        return {
            'success': True,
            'error': None,
            'data': result
        }
    
    except Exception as e:
        return {
            'success': False,
            'error': f'Processing error: {str(e)}',
            'data': None
        }


def process_multiple_posts(posts):
    """
    Process multiple posts in batch
    Returns aggregated results and statistics
    """
    is_valid, error = h.validate_list_input(posts)
    if not is_valid:
        return {
            'success': False,
            'error': error,
            'data': None
        }
    
    results = []
    successful = 0
    failed = 0
    
    for i, post in enumerate(posts):
        result = process_single_post(post)
        result['post_index'] = i
        results.append(result)
        
        if result['success']:
            successful += 1
        else:
            failed += 1
    
    return {
        'success': True,
        'error': None,
        'data': {
            'total_posts': len(posts),
            'successful': successful,
            'failed': failed,
            'results': results,
            'batch_stats': h.calculate_batch_stats(results)
        }
    }


def get_post_summary(text):
    """
    Get quick summary of post content
    Returns basic statistics about the post
    """
    is_valid, error = h.validate_post_content(text)
    if not is_valid:
        return {
            'valid': False,
            'error': error,
            'summary': None
        }
    
    try:
        summary = h.get_post_summary(text)
        
        return {
            'valid': True,
            'error': None,
            'summary': summary
        }
    
    except Exception as e:
        return {
            'valid': False,
            'error': f'Summary error: {str(e)}',
            'summary': None
        }


def moderate_post(text):
    """
    Moderate post content using DFA-based classification
    Orchestrates preprocessing and classification logic
    
    Returns dict with:
        - success: bool
        - error: str or None
        - data: dict with category, violations, original_text
    """
    if not text:
        return {
            'success': False,
            'error': 'Empty text',
            'data': None
        }
    
    try:
        tokenized = pp.tokenize_post(text)
        words = h.prepare_text_for_moderation(tokenized['normalized_text'])
        
        category, violations = cm.classify_post(words, tokenized)
        
        return {
            'success': True,
            'error': None,
            'data': {
                'category': category,
                'violations': violations,
                'original_text': text
            }
        }
    
    except Exception as e:
        return {
            'success': False,
            'error': f'Moderation error: {str(e)}',
            'data': None
        }


def moderate_multiple_posts(posts):
    """
    Moderate multiple posts in batch
    Returns aggregated moderation results
    """
    is_valid, error = h.validate_list_input(posts)
    if not is_valid:
        return {
            'success': False,
            'error': error,
            'data': None
        }
    
    results = []
    categories_count = {'safe': 0, 'needs_review': 0, 'violation': 0}
    
    for i, post in enumerate(posts):
        result = moderate_post(post)
        
        if result['success']:
            result['post_index'] = i
            results.append(result)
            
            category = result['data']['category']
            if category in categories_count:
                categories_count[category] += 1
    
    return {
        'success': True,
        'error': None,
        'data': {
            'total_posts': len(posts),
            'results': results,
            'summary': categories_count
        }
    }


def transform_post(text):
    """
    Transform post using FST - replaces offensive words with ***
    Combines moderation result with transformation
    
    Returns dict with:
        - transformed_text: censored version
        - replacements: list of replaced words
        - warning: moderation warning message
        - suggested_actions: list of recommended actions
    """
    if not text:
        return {
            'success': False,
            'error': 'Empty text',
            'data': None
        }
    
    try:
        moderation_result = moderate_post(text)
        
        if not moderation_result['success']:
            return moderation_result
        
        data = moderation_result['data']
        category = data['category']
        violations = data['violations']
        
        censored_text, replacements = pt.transform_post_text(text)
        warning = pt.generate_warning_message(category, violations)
        actions = pt.generate_moderation_actions(category, violations)
        
        return {
            'success': True,
            'error': None,
            'data': {
                'original_text': text,
                'transformed_text': censored_text,
                'replacements': replacements,
                'category': category,
                'violations': violations,
                'warning': warning,
                'suggested_actions': actions,
                'requires_moderation': category != 'safe'
            }
        }
    
    except Exception as e:
        return {
            'success': False,
            'error': f'Transformation error: {str(e)}',
            'data': None
        }


def validate_and_visualize_post(text, grammar_path='src/model/post_grammar.tx', display_text=None):
    """
    Validate post structure using CFG and generate HTML preview
    
    Args:
        text: Original text for validation
        grammar_path: Path to grammar file
        display_text: Optional transformed text to display in HTML (if None, uses text)
    
    Returns dict with:
        - valid: bool indicating if post structure is valid
        - html_preview: HTML content for preview
        - full_html_page: Complete HTML page with styles
        - enhancements: list of available enhancement options
    """
    if not text:
        return {
            'success': False,
            'error': 'Empty text',
            'data': None
        }
    
    try:
        is_valid, result = pv.validate_post(text, grammar_path)
        
        if not is_valid:
            return {
                'success': False,
                'error': result,
                'data': None
            }
        
        html_content = pv.generate_html_from_model(result, text, display_text)
        
        full_html = pv.generate_full_html(html_content)
        enhancements = pv.get_enhancement_suggestions()
        
        return {
            'success': True,
            'error': None,
            'data': {
                'original_text': text,
                'valid': True,
                'html_preview': html_content,
                'full_html_page': full_html,
                'enhancements': enhancements
            }
        }
    
    except Exception as e:
        return {
            'success': False,
            'error': f'Validation error: {str(e)}',
            'data': None
        }


def process_complete_pipeline(text, grammar_path='src/model/post_grammar.tx'):
    """
    Execute complete pipeline: preprocess -> moderate -> transform -> validate -> visualize
    
    This is the main orchestration function that combines all processing steps
    
    Returns dict with all results from each stage:
        - preprocessing: tokenization and extraction
        - moderation: classification and violations
        - transformation: censored text and actions
        - visualization: HTML preview and validation
    """
    if not text:
        return {
            'success': False,
            'error': 'Empty text',
            'data': None
        }
    
    try:
        preprocessing_result = process_single_post(text)
        if not preprocessing_result['success']:
            return preprocessing_result
        
        moderation_result = moderate_post(text)
        if not moderation_result['success']:
            return moderation_result
        
        transformation_result = transform_post(text)
        if not transformation_result['success']:
            return transformation_result
        
        transformed_text = transformation_result['data']['transformed_text']
        
        visualization_result = validate_and_visualize_post(text, grammar_path, display_text=transformed_text)
        if not visualization_result['success']:
            return visualization_result
        
        return {
            'success': True,
            'error': None,
            'data': {
                'preprocessing': preprocessing_result['data'],
                'moderation': moderation_result['data'],
                'transformation': transformation_result['data'],
                'visualization': visualization_result['data']
            }
        }
    
    except Exception as e:
        return {
            'success': False,
            'error': f'Pipeline error: {str(e)}',
            'data': None
        }