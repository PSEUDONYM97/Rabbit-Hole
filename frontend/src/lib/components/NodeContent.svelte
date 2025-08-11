<script>
  import { createEventDispatcher, onMount } from 'svelte';
  
  const dispatch = createEventDispatcher();
  export let content = '';
  
  let selectedText = '';
  let showRabbitHoleButton = false;
  let buttonPosition = { x: 0, y: 0 };
  let isContentStreaming = false;
  
  let processedContent = '';
  
  // Process markdown-style content and make links clickable
  $: {
    const wasStreaming = isContentStreaming;
    processedContent = processContent(content);
    
    // Detect if content is actively streaming (changing rapidly)
    if (content && content.includes('🧠 Generating content...')) {
      isContentStreaming = false; // Initial loading, not streaming
    } else if (wasStreaming !== isContentStreaming) {
      isContentStreaming = content.length < 500; // Assume streaming if content is short and growing
    }
  }
  
  // Hide rabbit hole button only on explicit user actions
  onMount(() => {
    const handleClickOutside = (event) => {
      // Only hide if clicking outside article AND not during streaming
      if (showRabbitHoleButton && 
          !event.target.closest('.rabbit-hole-button') && 
          !event.target.closest('article') &&
          !isContentStreaming) {
        hideRabbitHoleButton();
      }
    };
    
    document.addEventListener('click', handleClickOutside);
    
    return () => {
      document.removeEventListener('click', handleClickOutside);
    };
  });
  
  function processContent(rawContent) {
    if (!rawContent) return '';
    
    // Convert markdown-style content to HTML with clickable links
    let processed = rawContent
      // Headers
      .replace(/^# (.+)$/gm, '<h1>$1</h1>')
      .replace(/^## (.+)$/gm, '<h2>$1</h2>')
      .replace(/^### (.+)$/gm, '<h3>$1</h3>')
      
      // Bold and italic
      .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
      .replace(/\*(.+?)\*/g, '<em>$1</em>')
      
      // Lists
      .replace(/^• (.+)$/gm, '<li>$1</li>')
      .replace(/(<li>.*<\/li>)/gs, '<ul>$1</ul>')
      
      // Paragraphs with better spacing
      .split('\n\n')
      .map(paragraph => {
        if (paragraph.startsWith('<h') || paragraph.startsWith('<ul') || paragraph.includes('<li>')) {
          return paragraph;
        }
        return paragraph.trim() ? `<p class="mb-6">${paragraph.replace(/\n/g, '<br>')}</p>` : '';
      })
      .join('\n\n')
      
      // Clickable node links [[term]] and [term]
      .replace(/\[\[([^\]]+)\]\]/g, '<button class="node-link" data-topic="$1" tabindex="0" role="button" aria-label="Explore $1">$1</button>')
      .replace(/\[([^\]]+)\]/g, '<button class="node-link" data-topic="$1" tabindex="0" role="button" aria-label="Explore $1">$1</button>');
    
    // Note: Removed automatic word highlighting - users will select text manually
    
    return processed;
  }
  
  function handleClick(event) {
    if (event.target.classList.contains('node-link')) {
      const topic = event.target.dataset.topic;
      dispatch('nodeClick', { topic: topic.toLowerCase().replace(/\s+/g, '-') });
    }
  }
  
  function handleTextSelection(event) {
    // Don't process new selections during streaming
    if (isContentStreaming && showRabbitHoleButton) return;
    
    setTimeout(() => {
      const selection = window.getSelection();
      const text = selection.toString().trim();
      
      if (text.length > 0 && text.length <= 100) { // Max 100 chars
        selectedText = text;
        
        // Get selection position
        const range = selection.getRangeAt(0);
        const rect = range.getBoundingClientRect();
        
        buttonPosition = {
          x: rect.left + (rect.width / 2),
          y: rect.top - 10
        };
        
        showRabbitHoleButton = true;
      } else if (!isContentStreaming) {
        // Only hide if we're not streaming content
        hideRabbitHoleButton();
      }
    }, 10);
  }
  
  function hideRabbitHoleButton() {
    showRabbitHoleButton = false;
    selectedText = '';
    isContentStreaming = false;
    // Don't clear selection automatically - let user control it
  }
  
  function createRabbitHole() {
    if (selectedText) {
      dispatch('nodeClick', { topic: selectedText.toLowerCase().replace(/\s+/g, '-') });
      hideRabbitHoleButton();
      window.getSelection().removeAllRanges();
    }
  }
  
  function handleKeydown(event) {
    if (event.target.classList.contains('node-link') && (event.key === 'Enter' || event.key === ' ')) {
      event.preventDefault();
      const topic = event.target.dataset.topic;
      dispatch('nodeClick', { topic: topic.toLowerCase().replace(/\s+/g, '-') });
    }
    
    if (event.key === 'Escape') {
      hideRabbitHoleButton();
    }
  }
</script>

<!-- Selection Button - Sticky during streaming -->
{#if showRabbitHoleButton}
  <div 
    class="fixed z-50 transform -translate-x-1/2 -translate-y-full"
    style="left: {buttonPosition.x}px; top: {buttonPosition.y}px;"
  >
    <div class="flex items-center gap-2">
      <button
        class="rabbit-hole-button px-4 py-2 bg-gradient-to-r from-purple-500 to-pink-500 text-white rounded-lg 
               hover:from-purple-600 hover:to-pink-600 shadow-lg hover:shadow-xl 
               transition-all duration-200 font-medium text-sm whitespace-nowrap
               border-2 border-white {isContentStreaming ? 'animate-pulse' : ''}"
        on:click={createRabbitHole}
      >
        🕳️ Dive into the Rabbit Hole
      </button>
      <button
        class="px-2 py-2 bg-gray-500 text-white rounded-lg hover:bg-gray-600 
               transition-all duration-200 text-xs"
        on:click={hideRabbitHoleButton}
        title="Cancel"
      >
        ✕
      </button>
    </div>
  </div>
{/if}

<article 
  class="prose prose-lg max-w-none bg-white rounded-xl shadow-sm border border-gray-100 p-8 depth-transition select-text"
  on:click={handleClick}
  on:keydown={handleKeydown}
  on:mouseup={handleTextSelection}
  on:touchend={handleTextSelection}
  role="article"
>
  {@html processedContent}
</article>

<style>
  :global(.node-link) {
    @apply inline-block px-2 py-1 text-rabbit-600 bg-rabbit-50 border border-rabbit-200 
           rounded-md font-medium text-sm hover:bg-rabbit-100 hover:border-rabbit-300
           hover:text-rabbit-700 hover:shadow-sm cursor-pointer transition-all duration-200
           no-underline;
  }
  
  /* Removed concept-link styles - now using text selection */
  
  /* Text selection styling */
  :global(::selection) {
    background-color: rgba(147, 51, 234, 0.2);
    color: rgb(147, 51, 234);
  }
  
  :global(article) {
    user-select: text;
    -webkit-user-select: text;
    -moz-user-select: text;
    -ms-user-select: text;
  }
  
  :global(.node-link:hover) {
    transform: translateY(-1px);
  }
  
  :global(article h1) {
    @apply text-3xl font-bold text-gray-900 mb-6 pb-2 border-b border-gray-200;
  }
  
  :global(article h2) {
    @apply text-2xl font-semibold text-gray-800 mt-8 mb-4;
  }
  
  :global(article h3) {
    @apply text-xl font-semibold text-gray-700 mt-6 mb-3;
  }
  
  :global(article p) {
    @apply text-gray-700 leading-relaxed mb-4;
  }
  
  :global(article ul) {
    @apply space-y-2 mb-6;
  }
  
  :global(article li) {
    @apply text-gray-700 leading-relaxed;
  }
  
  :global(article strong) {
    @apply text-gray-900 font-semibold;
  }
  
  :global(article em) {
    @apply text-gray-600 italic;
  }
</style>