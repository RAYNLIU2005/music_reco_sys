package com.example.yin.service;

import com.example.yin.domain.Song;
import com.example.yin.service.impl.SongServiceImpl;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonProperty;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.web.client.RestTemplateBuilder;
import org.springframework.http.ResponseEntity;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestClientException;
import org.springframework.web.client.RestTemplate;
import org.springframework.web.util.UriComponentsBuilder;

import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;

@Service
public class RecommendationFacade {

    private static final Logger logger = LoggerFactory.getLogger(RecommendationFacade.class);

    private final SongServiceImpl songService;
    private final RestTemplate restTemplate;

    @Value("${recommendation.service.base-url:http://recommend-api:8000}")
    private String recommendationBaseUrl;

    @Autowired
    public RecommendationFacade(SongServiceImpl songService, RestTemplateBuilder restTemplateBuilder) {
        this(songService, restTemplateBuilder.build());
    }

    RecommendationFacade(SongServiceImpl songService, RestTemplate restTemplate) {
        this.songService = songService;
        this.restTemplate = restTemplate;
    }

    public List<Song> recommendSongs(int userId, String style, int size) {
        List<String> recommendedIds = fetchRecommendedSongIds(userId, style, size);
        if (recommendedIds.isEmpty()) {
            return songService.hotSong(size);
        }

        List<Song> candidates = songService.songRecommend(recommendedIds);
        if (candidates == null || candidates.isEmpty()) {
            return songService.hotSong(size);
        }

        Map<Integer, Song> songById = new LinkedHashMap<>();
        for (Song song : candidates) {
            if (song != null && song.getId() != null) {
                songById.put(song.getId(), song);
            }
        }

        List<Song> ordered = new ArrayList<>();
        for (String recommendedId : recommendedIds) {
            try {
                Song song = songById.get(Integer.valueOf(recommendedId));
                if (song != null) {
                    ordered.add(song);
                }
            } catch (NumberFormatException ignored) {
                logger.debug("Ignore non-numeric recommendation id {}", recommendedId);
            }
        }

        return ordered.isEmpty() ? songService.hotSong(size) : ordered;
    }

    public List<Song> recommendFallbackSongs(int size) {
        return songService.hotSong(size);
    }

    private List<String> fetchRecommendedSongIds(int userId, String style, int size) {
        String url = UriComponentsBuilder.fromHttpUrl(recommendationBaseUrl)
                .path("/recommendations/songs")
                .queryParam("user_id", userId)
                .queryParam("style", style)
                .queryParam("size", size)
                .toUriString();

        try {
            ResponseEntity<RecommendationResponse> response = restTemplate.getForEntity(url, RecommendationResponse.class);
            RecommendationResponse body = response.getBody();
            if (body == null || body.songIds == null || body.songIds.isEmpty()) {
                return Collections.emptyList();
            }
            return body.songIds.stream().map(String::valueOf).collect(Collectors.toList());
        } catch (RestClientException e) {
            logger.warn("Recommendation service unavailable, fallback to hot songs", e);
            return Collections.emptyList();
        }
    }

    @JsonIgnoreProperties(ignoreUnknown = true)
    static class RecommendationResponse {
        @JsonProperty("user_id")
        public String userId;

        @JsonProperty("song_ids")
        public List<Integer> songIds;

        public String source;
    }
}
