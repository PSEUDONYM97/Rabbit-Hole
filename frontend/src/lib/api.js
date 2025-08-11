/**
 * API client for Deep in the Rabbit Hole backend
 */

const API_BASE_URL = 'http://127.0.0.1:8000';

export class RabbitHoleAPI {
  /**
   * Generate content for a topic using AI (non-streaming)
   * @param {string} topic - The topic to explore
   * @param {string} depth - Complexity level (elementary, middle_school, high_school, undergrad, phd)
   * @param {string} mode - Content mode (fact, story, build)
   * @returns {Promise<Object>} Generated content with links
   */
  async generateContent(topic, depth = 'middle_school', mode = 'fact') {
    try {
      const response = await fetch(`${API_BASE_URL}/test-generate`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ topic, depth, mode })
      });

      if (!response.ok) {
        throw new Error(`API Error: ${response.status}`);
      }

      const data = await response.json();
      
      if (!data.success) {
        throw new Error(data.error || 'Content generation failed');
      }

      return {
        topic: data.topic,
        content: data.content,
        links: data.links || [],
        model: data.model,
        success: true
      };
    } catch (error) {
      console.error('Content generation error:', error);
      return {
        topic,
        content: `# Error\n\nFailed to generate content for "${topic}". Please try again.\n\nError: ${error.message}`,
        links: [],
        success: false
      };
    }
  }

  /**
   * Generate content with streaming (real-time display)
   * @param {string} topic - The topic to explore
   * @param {string} depth - Complexity level
   * @param {string} mode - Content mode
   * @param {Function} onChunk - Callback for each content chunk
   * @param {AbortSignal} signal - For canceling requests
   * @returns {Promise<Object>} Final result
   */
  async generateContentStream(topic, depth = 'middle_school', mode = 'fact', onChunk, signal) {
    try {
      const response = await fetch(`${API_BASE_URL}/test-generate-stream`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ topic, depth, mode }),
        signal // Add abort signal for cancellation
      });

      if (!response.ok) {
        throw new Error(`API Error: ${response.status}`);
      }

      const reader = response.body.getReader();
      const decoder = new TextDecoder();
      let fullContent = '';

      while (true) {
        const { value, done } = await reader.read();
        if (done) break;

        const chunk = decoder.decode(value);
        const lines = chunk.split('\n');
        
        for (const line of lines) {
          if (line.startsWith('data: ')) {
            try {
              const data = JSON.parse(line.slice(6));
              
              if (data.error) {
                throw new Error(data.error);
              }
              
              if (data.content) {
                fullContent += data.content;
                // Call the callback with the new content
                if (onChunk) {
                  onChunk(fullContent);
                }
              }
              
              if (data.done) {
                break;
              }
            } catch (parseError) {
              // Skip malformed JSON lines
              continue;
            }
          }
        }
      }

      // Extract links from final content
      const linkPattern = /\[\[([^\]]+)\]\]/g;
      const matches = [...fullContent.matchAll(linkPattern)];
      const links = [...new Set(matches.map(match => match[1]))];

      return {
        topic,
        content: fullContent,
        links,
        model: 'qwen2.5:7b',
        success: true
      };

    } catch (error) {
      console.error('Streaming error:', error);
      const errorContent = `# Error\n\nFailed to generate content for "${topic}". Please try again.\n\nError: ${error.message}`;
      if (onChunk) {
        onChunk(errorContent);
      }
      return {
        topic,
        content: errorContent,
        links: [],
        success: false
      };
    }
  }

  /**
   * Check if the backend is healthy
   * @returns {Promise<Object>} Health status
   */
  async checkHealth() {
    try {
      const response = await fetch(`${API_BASE_URL}/health`);
      return await response.json();
    } catch (error) {
      return { status: 'unhealthy', error: error.message };
    }
  }

  /**
   * Transform topic string to URL-friendly format
   * @param {string} topic - Raw topic string
   * @returns {string} URL-friendly topic
   */
  formatTopic(topic) {
    return topic.toLowerCase().replace(/\s+/g, '-');
  }

  /**
   * Transform URL-friendly topic back to display format
   * @param {string} slug - URL-friendly topic
   * @returns {string} Display-friendly topic
   */
  displayTopic(slug) {
    return slug.replace(/-/g, ' ')
              .replace(/\b\w/g, l => l.toUpperCase());
  }
}

export const api = new RabbitHoleAPI();