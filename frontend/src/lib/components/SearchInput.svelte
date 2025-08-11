<script>
  import { createEventDispatcher } from 'svelte';
  
  const dispatch = createEventDispatcher();
  let searchValue = '';
  let isLoading = false;
  
  const suggestions = [
    'steam engines', 'quantum physics', 'why cats purr', 'sourdough bread',
    'black holes', 'photosynthesis', 'ancient rome', 'neural networks'
  ];
  
  function handleSubmit() {
    if (searchValue.trim()) {
      isLoading = true;
      dispatch('search', { topic: searchValue.trim().toLowerCase().replace(/\s+/g, '-') });
      
      // Simulate loading delay
      setTimeout(() => {
        isLoading = false;
      }, 1000);
    }
  }
  
  function handleKeydown(event) {
    if (event.key === 'Enter') {
      handleSubmit();
    }
  }
  
  function selectSuggestion(suggestion) {
    searchValue = suggestion;
    handleSubmit();
  }
</script>

<div class="max-w-2xl mx-auto">
  <div class="relative">
    <input
      type="text"
      bind:value={searchValue}
      on:keydown={handleKeydown}
      placeholder="What are you curious about?"
      class="w-full px-6 py-4 text-lg border-2 border-gray-200 rounded-xl
             focus:border-rabbit-400 focus:ring-4 focus:ring-rabbit-100 
             focus:outline-none transition-all duration-200
             placeholder-gray-400 bg-white shadow-sm"
      disabled={isLoading}
    />
    
    <button
      on:click={handleSubmit}
      disabled={isLoading || !searchValue.trim()}
      class="absolute right-3 top-1/2 transform -translate-y-1/2
             px-4 py-2 bg-rabbit-500 text-white rounded-lg
             hover:bg-rabbit-600 disabled:opacity-50 disabled:cursor-not-allowed
             transition-all duration-200 flex items-center gap-2"
    >
      {#if isLoading}
        <div class="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
        <span>Thinking...</span>
      {:else}
        <span>🔍</span>
      {/if}
    </button>
  </div>
  
  <!-- Suggestions -->
  <div class="mt-4 text-center">
    <p class="text-sm text-gray-500 mb-2">Try:</p>
    <div class="flex flex-wrap justify-center gap-2">
      {#each suggestions as suggestion}
        <button
          on:click={() => selectSuggestion(suggestion)}
          class="px-3 py-1 text-sm bg-gray-100 text-gray-700 rounded-full
                 hover:bg-rabbit-100 hover:text-rabbit-700 transition-colors duration-200"
        >
          "{suggestion}"
        </button>
      {/each}
    </div>
  </div>
</div>