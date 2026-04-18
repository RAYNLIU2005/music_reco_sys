package com.example.yin.service;

import com.example.yin.domain.Song;
import com.example.yin.service.impl.SongServiceImpl;
import org.mockito.Mock;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.springframework.boot.web.client.RestTemplateBuilder;
import org.springframework.http.HttpMethod;
import org.springframework.http.MediaType;
import org.springframework.test.util.ReflectionTestUtils;
import org.springframework.test.web.client.ExpectedCount;
import org.springframework.test.web.client.MockRestServiceServer;
import org.springframework.web.client.RestTemplate;
import org.mockito.junit.jupiter.MockitoExtension;

import java.util.Arrays;
import java.util.Collections;
import java.util.List;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.method;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.requestTo;
import static org.springframework.test.web.client.response.MockRestResponseCreators.withSuccess;
import static org.springframework.test.web.client.response.MockRestResponseCreators.withServerError;

@ExtendWith(MockitoExtension.class)
public class RecommendationFacadeTest {

    @Mock
    private SongServiceImpl songService;

    private MockRestServiceServer server;

    private RecommendationFacade recommendationFacade;

    @BeforeEach
    public void setUp() {
        RestTemplate restTemplate = new RestTemplateBuilder().build();
        this.server = MockRestServiceServer.bindTo(restTemplate).ignoreExpectOrder(true).build();
        this.recommendationFacade = new RecommendationFacade(songService, restTemplate);
        ReflectionTestUtils.setField(recommendationFacade, "recommendationBaseUrl", "http://recommend-api:8000");
    }

    @Test
    public void shouldReturnSongsInRecommendationOrder() {
        server.expect(ExpectedCount.once(),
                        requestTo("http://recommend-api:8000/recommendations/songs?user_id=7&style=rock&size=3"))
                .andExpect(method(HttpMethod.GET))
                .andRespond(withSuccess("{\"user_id\":\"7\",\"song_ids\":[3,1,2],\"source\":\"redis-hot\"}", MediaType.APPLICATION_JSON));

        when(songService.songRecommend(eq(Arrays.asList("3", "1", "2"))))
                .thenReturn(Arrays.asList(song(1, "song-1"), song(2, "song-2"), song(3, "song-3")));

        List<Song> songs = recommendationFacade.recommendSongs(7, "rock", 3);

        assertEquals(Arrays.asList(3, 1, 2), Arrays.asList(songs.get(0).getId(), songs.get(1).getId(), songs.get(2).getId()));
        server.verify();
    }

    @Test
    public void shouldFallbackToHotSongsWhenRecommendationServiceFails() {
        server.expect(ExpectedCount.once(),
                        requestTo("http://recommend-api:8000/recommendations/songs?user_id=9&style=rock&size=2"))
                .andExpect(method(HttpMethod.GET))
                .andRespond(withServerError());

        when(songService.hotSong(2)).thenReturn(Arrays.asList(song(10, "hot-1"), song(11, "hot-2")));

        List<Song> songs = recommendationFacade.recommendSongs(9, "rock", 2);

        assertEquals(Arrays.asList(10, 11), Arrays.asList(songs.get(0).getId(), songs.get(1).getId()));
        verify(songService).hotSong(2);
        server.verify();
    }

    @Test
    public void shouldFallbackToHotSongsWhenRecommendationIsEmpty() {
        server.expect(ExpectedCount.once(),
                        requestTo("http://recommend-api:8000/recommendations/songs?user_id=12&style=rock&size=2"))
                .andExpect(method(HttpMethod.GET))
                .andRespond(withSuccess("{\"user_id\":\"12\",\"song_ids\":[],\"source\":\"empty\"}", MediaType.APPLICATION_JSON));

        when(songService.hotSong(2)).thenReturn(Collections.singletonList(song(20, "fallback")));

        List<Song> songs = recommendationFacade.recommendSongs(12, "rock", 2);

        assertEquals(Collections.singletonList(20), Collections.singletonList(songs.get(0).getId()));
        verify(songService).hotSong(2);
        server.verify();
    }

    private Song song(int id, String name) {
        Song song = new Song();
        song.setId(id);
        song.setName(name);
        return song;
    }
}
