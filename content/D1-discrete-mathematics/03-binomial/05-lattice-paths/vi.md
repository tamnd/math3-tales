---
title: Lúc nào cũng dẫn trước
form: 2
quote: "Thua thì tôi chịu được. Tôi chỉ không chịu được cảnh dẫn trước cả tiếng đồng hồ rồi mới thua."
by: "Một ứng viên hội đồng bến cảng"
---

Kẻ được đem ra bỏ phiếu thì ngủ suốt cuộc bỏ phiếu. Hắn cuộn tròn trong nắng trên viên đá cao nhất của bậc thang bến cảng, và câu hỏi chính là chuyện ấy: chú mèo Euclid có được ngủ trên bậc thang không? Mười người ở bến cảng đã thả phiếu vào cái xô của bà trông bậc thang. Có sáu phiếu thuận và bốn phiếu chống.

Vậy là đã biết kết quả. Nhưng theo một lệ cũ của bến cảng, vẫn phải đọc to từng lá phiếu, hết lá này đến lá khác. Bà cụ khuấy cái xô rồi rút phiếu. Oliver đã học được cách cược thứ gì nhỏ hơn một bữa trưa, nên cậu đặt một chiếc cúc áo lên bậc đá. Sáu trên bốn là thắng rõ, cậu nghĩ. Vậy bên thuận chắc sẽ dẫn trước từ lá phiếu đầu đến lá phiếu cuối.

## Cuộc bỏ phiếu đi xuống bậc thang

Nước ròng thấp như mỗi năm chỉ có một lần, nên bậc thang khô xuống tận bậc $10$. Alice muốn nhìn thấy việc đọc phiếu, và cô dùng luôn bậc thang. Cô đứng cạnh chú mèo trên viên đá cao nhất. Mỗi phiếu thuận, cô nhảy xuống sang phải. Mỗi phiếu chống, cô nhảy xuống sang trái. Bà cụ đọc:

$$\begin{aligned}&\text{thuận, thuận, chống, thuận, chống,}\\&\text{chống, thuận, chống, thuận, thuận.}\end{aligned}$$

![Hình 1. Lần đọc phiếu thành một đường xuống bậc thang. Đường nét đứt là đường hòa.](figs/01-vi.svg)

Từ viên đá cao nhất, ta kẻ được một đường thẳng chạy dọc xuống chính giữa bậc thang. Nếu Alice đứng bên phải đường ấy thì bên thuận dẫn trước. Nếu cô đứng ngay trên đường thì hai bên hòa. Lúc đầu bên thuận dẫn trước, nhưng sau lá phiếu thứ sáu Alice đứng trên đường, với ba phiếu thuận và ba phiếu chống. Oliver mất chiếc cúc áo.

Lại xui nữa chăng? Mỗi đường xuống có sáu cú nhảy sang phải và bốn cú nhảy sang trái là một thứ tự đọc phiếu, và có $\binom{10}4=210$ thứ tự như thế. Nếu cái xô được khuấy kỹ thì mọi thứ tự có khả năng như nhau. Ta gọi một thứ tự là tốt nếu bên thuận dẫn trước sau mỗi lá phiếu. Trong $210$ thứ tự có bao nhiêu thứ tự tốt? Đó là **bài toán bỏ phiếu**.

## Ba trên hai

Bà cụ quét sạch một viên đá, và Alice lấy phấn vẽ lên đó một cuộc bỏ phiếu nhỏ hơn, ba phiếu thuận và hai phiếu chống. Chỉ có $\binom52=10$ thứ tự đọc, nên vẽ ra hết được. P là cú nhảy sang phải cho phiếu thuận, T là cú nhảy sang trái cho phiếu chống.

![Hình 2. Cả mười thứ tự của ba phiếu thuận và hai phiếu chống. Bốn thứ tự có phiếu chống ra đầu tiên, bốn thứ tự mở đầu bằng phiếu thuận mà vẫn chạm đường hòa, và hai thứ tự là tốt.](figs/02-vi.svg)

Chỉ có hai thứ tự tốt, P P P T T và P P T P T. Các thứ tự khác đều chạm đường hòa. Một số chạm vì lá phiếu đầu tiên là phiếu chống: khi ấy bên thuận bị dẫn ngay, mà cuối cùng bên thuận thắng, nên Alice phải quay lại qua đường hòa. Có $4$ thứ tự như thế. Số còn lại mở đầu bằng phiếu thuận rồi về sau bị đuổi kịp. Cũng có $4$ thứ tự như thế.

Bốn và bốn. Đó có phải tình cờ? Với sáu trên bốn thì phải vẽ $210$ hình mới biết được. Những thứ tự mở đầu bằng phiếu chống thì dễ đếm: chín lá phiếu kia gồm sáu phiếu thuận và ba phiếu chống, nên có $\binom93=84$ thứ tự. Những thứ tự mở đầu thuận lợi rồi về sau hỏng mới là phần khó. Không công thức nào ở các chương trước đếm được ngay chúng.

## Nếp gấp

Giáo sư Abel đã vẽ lần đọc phiếu buổi sáng lên một tờ giấy mỏng. Bây giờ ông gấp tờ giấy theo đường hòa, nhưng chỉ gấp phần trên, xuống đến viên đá đầu tiên mà ở đó Alice chạm đường hòa. Phần ở dưới vẫn nằm nguyên chỗ cũ.

![Hình 3. Phần trên, xuống đến lần hòa đầu, được gấp qua đường hòa. Bây giờ đường xuống mở đầu bằng phiếu chống, và kết thúc ở cùng viên đá ấy.](figs/03-vi.svg)

Trên giấy hiện ra một đường xuống mới. Ở phần được gấp, mọi cú nhảy sang phải đã thành cú nhảy sang trái, và mọi cú nhảy sang trái đã thành cú nhảy sang phải. Đường xuống không bị đứt, vì chỗ gấp là một viên đá nằm trên đường hòa, và viên đá như thế thì gấp xong vẫn ở nguyên chỗ. Đường mới vẫn kết thúc ở viên đá cũ, với sáu phiếu thuận và bốn phiếu chống. Nhưng bây giờ đường ấy mở đầu bằng phiếu chống.

Vậy là một thứ tự khó biến thành một thứ tự dễ. Có quay lại được không? Hãy lấy một thứ tự bất kỳ mở đầu bằng phiếu chống. Lúc đầu bên thuận bị dẫn, và cuối cùng bên thuận dẫn trước. Mỗi lá phiếu chỉ làm khoảng cách thay đổi đúng một, nên không thể nhảy qua chỗ hòa. Đường xuống phải có một lần đầu tiên chạm đường hòa. Gấp phần ở trên viên đá ấy, ta được một thứ tự mở đầu bằng phiếu thuận và chạm đường hòa. Vẫn nếp gấp ấy đưa ta đi rồi đưa ta về.

Như thế ta ghép được từng cặp. Mỗi thứ tự mở đầu bằng phiếu thuận mà chạm đường hòa có đúng một bạn ghép trong số các thứ tự mở đầu bằng phiếu chống, và không bên nào thừa ra ai. Vậy phần khó cũng có $84$ thứ tự, mà chẳng ai phải vẽ chúng ra. Cách làm này gọi là **nguyên lý đối xứng gương**, vì đường hòa giống như một tấm gương.

$$210-84-84=42,\qquad \frac{42}{210}=\frac15.$$

Cứ năm lần đọc phiếu thì Oliver giữ được chiếc cúc áo một lần.

![Hình 4. Hai trăm mười thứ tự của một cuộc bỏ phiếu sáu trên bốn.](figs/04-vi.svg)

::: {.verse}
**Bỏ phiếu cho mèo**

| Sáu người ưng, bốn lắc đầu,
| Đọc to từng phiếu, trước sau rõ ràng.
| Thuận đi trước, dáng nghênh ngang,
| Rồi sau sáu phiếu, hai hàng bằng nhau.
| Gấp theo vạch giữa thật mau,
| Chống lên đi trước, đường sau vẫn còn.
| Trên cao, mèo ngủ thật ngon,
| Chẳng hay thuận chống, cuộn tròn nắng trưa.
:::

## Sáu mươi trên bốn mươi

Còn một cách nói ngắn hơn nữa. Trong mười lá phiếu có bốn phiếu chống, và lá nào cũng có khả năng ra đầu tiên như nhau. Vậy trong $\frac4{10}$ số thứ tự, phiếu chống ra đầu tiên. Nếp gấp cho thêm đúng từng ấy nữa. Do đó $\frac8{10}$ số thứ tự là hỏng, và $\frac2{10}$ là tốt.

Lý do ấy không hề dựa vào số mười. Với sáu mươi phiếu thuận và bốn mươi phiếu chống, phiếu chống ra đầu tiên trong $\frac{40}{100}$ số thứ tự, $\frac{80}{100}$ là hỏng, và lại còn $\frac15$. Thành phố đông hơn chẳng giúp gì cho bên thắng. Chỉ tỉ lệ phiếu là đáng kể.

| Thuận và chống | Chống ra đầu tiên | Tất cả thứ tự hỏng | Luôn dẫn trước |
|---|---|---|---|
| $3$ và $2$ | $\frac25$ | $\frac45$ | $\frac15$ |
| $6$ và $4$ | $\frac4{10}$ | $\frac8{10}$ | $\frac15$ |
| $60$ và $40$ | $\frac{40}{100}$ | $\frac{80}{100}$ | $\frac15$ |
| $9$ và $1$ | $\frac1{10}$ | $\frac2{10}$ | $\frac45$ |

Nói chung, đó là hiệu số phiếu chia cho tổng số phiếu. Ngay cả khi thắng chín trên một, cứ năm lần đọc phiếu thì có một lần bên thắng không dẫn trước được từ đầu đến cuối.

## Không bao giờ bị dẫn

"Thế nếu hòa cũng không sao thì thế nào ạ?" Alice hỏi. Khi ấy bên thuận được phép đứng trên đường hòa, nhưng không bao giờ được sang bên trái. Với ba trên ba, tức là cuối cùng cũng hòa, có bao nhiêu thứ tự đọc mà bên thuận không lúc nào bị dẫn?

Thêm một lá phiếu là xong. Hãy đọc một phiếu thuận trước tất cả các phiếu khác. Khi ấy khoảng dẫn lúc nào cũng nhiều hơn trước một phiếu, và không bao giờ bị dẫn trở thành luôn dẫn trước. Bây giờ cuộc bỏ phiếu là bốn trên ba, có $\binom73=35$ thứ tự, và bên thuận luôn dẫn trước trong $\frac{4-3}{4+3}=\frac17$ số thứ tự ấy. Thứ tự nào trong số này cũng mở đầu bằng phiếu thuận, nếu không thì bên thuận bị dẫn ngay. Vậy ta lại bỏ được phiếu thuận đầu tiên đi, và còn $35:7=5$ thứ tự đọc.

![Hình 5. Năm thứ tự đọc của ba trên ba mà bên thuận không bao giờ bị dẫn, vẽ trên giấy kẻ ô vuông. Phiếu thuận đi sang phải, phiếu chống đi lên, và không đường nào vượt qua đường hòa.](figs/05-vi.svg)

Trên giấy kẻ ô vuông, vẫn hình ấy nhưng nằm nghiêng. Phiếu thuận là một bước sang phải, phiếu chống là một bước đi lên. Các nhà toán học gọi đó là **đường đi trên lưới**. Đường hòa chạy qua các góc ô, và nếp gấp đổi chỗ phải với lên. Những con số sinh ra khi hai bên bằng phiếu gọi là **số Catalan**.

| Thuận và chống | Tất cả thứ tự | Bên thuận không bao giờ bị dẫn |
|---|---|---|
| $1$ và $1$ | $2$ | $1$ |
| $2$ và $2$ | $6$ | $2$ |
| $3$ và $3$ | $20$ | $5$ |
| $4$ và $4$ | $70$ | $14$ |
| $5$ và $5$ | $252$ | $42$ |

Mỗi số ở cột giữa đứng chính giữa một bậc chẵn. Lần lượt chia chúng cho $2$, $3$, $4$, $5$ và $6$ từ trên xuống dưới, ta được các số Catalan. Lá phiếu thêm vào cũng cho ra điều này, và phần bí mật sẽ chỉ rõ.

## Con đường đã đi

![Hình 6. Một lần đánh cược, một đường thẳng và một nếp gấp.](figs/06-vi.svg)

Giáo sư vuốt tờ giấy cho phẳng lại. Nếp gấp vẫn còn đó. Một nếp gấp trên tờ giấy là chuyện nhỏ, vậy mà làm được điều mà vẽ cả $210$ đường cũng không làm tốt hơn: cho thấy những đường ta không đếm được nhiều đúng bằng những đường ta đếm được.

À, chú mèo được ở lại. Trong lúc ấy hắn đã dời xuống một viên đá để tránh bóng râm. Alice nhìn lại những con số trong ngày, $210$, $84$ và $42$, và số nào cũng chẵn. Hai bên mép bậc thang thì toàn số một, mà số một thì lẻ. Những viên đá nào lẻ, những viên đá nào chẵn? Có thể biết điều ấy mà không cần biết con số trên viên đá không?

## Bí mật toán học

> **Định nghĩa.** **Đường đi trên lưới** chạy theo các đường kẻ của giấy ô vuông, mỗi bước sang phải hoặc đi lên. Có $\binom{a+b}b$ đường đi trên lưới gồm $a$ bước sang phải và $b$ bước đi lên.
>
> **Nguyên lý đối xứng gương.** Xét các đường xuất phát bên phải một đường thẳng, kết thúc cũng ở bên phải và giữa chừng có chạm đường thẳng ấy. Gấp phần đường xuống đến lần chạm đầu tiên. Phép gấp này cho một song ánh từ các đường ấy đến tất cả các đường xuất phát từ điểm đối xứng của điểm đầu và có cùng điểm cuối.
>
> **Bài toán bỏ phiếu.** Cho $a>b\ge0$. Một cuộc bỏ phiếu có $a$ phiếu thuận và $b$ phiếu chống, và mọi thứ tự đọc phiếu có khả năng như nhau. Xác suất để bên thuận dẫn trước sau mỗi lá phiếu là
>
> $$\frac{a-b}{a+b}.$$
>
> **Không bao giờ bị dẫn.** Với $a\ge b\ge0$, số thứ tự đọc mà bên thuận không bao giờ bị dẫn là
>
> $$\frac{a+1-b}{a+1+b}\binom{a+1+b}b=\frac{a-b+1}{a+1}\binom{a+b}b.$$
>
> **Số Catalan.** Với $a=b=n$, số ấy là
>
> $$C_n=\frac1{n+1}\binom{2n}n.$$
>
> Trong bài toán bỏ phiếu, điểm đầu là viên đá sau phiếu thuận đầu tiên, và điểm đối xứng của điểm ấy là viên đá sau khi phiếu chống ra đầu tiên. **Song ánh** là cách ghép không để ai thừa ra ở bên nào, như ở chương 1. Hai vế của công thức cho trường hợp không bao giờ bị dẫn bằng nhau vì $\binom{a+1+b}b=\frac{a+1+b}{a+1}\binom{a+b}b$, và điều này suy ra từ công thức của chương 2. Với $a=b=3$, vế trái là $\frac17\cdot35=5$ và vế phải là $\frac14\cdot20=5$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Thứ tự đọc là một đường xuống | Thuận nhảy sang phải, chống nhảy sang trái | Biến việc dẫn trước thành một phía của đường hòa |
| Nguyên lý đối xứng gương | Gấp tờ giấy xuống đến lần hòa đầu | Đếm những đường có chạm một đường thẳng |
| Bài toán bỏ phiếu | Bốn trong mười lá phiếu có thể ra đầu và làm hỏng, nếp gấp nhân đôi số ấy | Cho xác suất luôn dẫn trước |
| Lá phiếu thêm vào | Đọc một phiếu thuận trước mọi phiếu khác | Biến không bao giờ bị dẫn thành luôn dẫn trước |
| Số Catalan | $1$, $2$, $5$, $14$, $42$ | Đếm các thứ tự kết thúc hòa mà bên thuận không bao giờ bị dẫn |

## Thử nghĩ xem

1. Trong một cuộc bỏ phiếu $7$ trên $3$, xác suất để bên thuận luôn dẫn trước là bao nhiêu? Và đó là mấy thứ tự trong $\binom{10}3=120$ thứ tự?
2. Vì sao chỉ gấp phần đường xuống đến lần hòa đầu, mà không gấp cả đường?
3. Với sáu trên bốn có $42$ thứ tự tốt. Với năm trên năm cũng có $42$ thứ tự mà bên thuận không bao giờ bị dẫn. Bạn có tìm ra lý do nhờ hai lá phiếu riêng lẻ không?

::: {.answers}
**Lời giải.** 1. Xác suất là $\frac{7-3}{7+3}=\frac25$, tức là $48$ trong $120$ thứ tự. Thử lại: phiếu chống ra đầu tiên trong $\binom92=36$ thứ tự, và $120-36-36=48$. 2. Nếu gấp cả đường thì điểm cuối cũng sang phía bên kia gương. Khi ấy có bốn phiếu thuận và sáu phiếu chống, và đó là một cuộc bỏ phiếu khác. Phần sau lần hòa phải giữ nguyên để kết quả giữ nguyên. Và phải là lần hòa đầu tiên, để lúc quay về ta biết gấp ở đâu. 3. Trong một thứ tự tốt của sáu trên bốn, lá phiếu đầu tiên là phiếu thuận. Bỏ lá ấy đi thì còn một thứ tự của năm trên bốn mà bên thuận không bao giờ bị dẫn. Trong một thứ tự của năm trên năm mà bên thuận không bao giờ bị dẫn, lá phiếu cuối phải là phiếu chống, vì nếu lá cuối là phiếu thuận thì ngay trước đó bên thuận đang bị dẫn. Bỏ lá ấy đi, ta lại được một thứ tự của năm trên bốn mà bên thuận không bao giờ bị dẫn. Vậy hai số ấy cùng đếm những thứ tự như nhau.
:::

## Ghi chú lịch sử

**Một cách trực tiếp hơn.** Joseph Bertrand nêu bài toán bỏ phiếu năm 1887 và giải luôn. Ông nhận xét rằng một kết quả đơn giản như thế có lẽ chứng minh được bằng một cách trực tiếp hơn. Ngay trong số ấy của tờ tạp chí thuộc viện hàn lâm Paris, Désiré André đưa ra một chứng minh như vậy. Người ta hay nói phương pháp đối xứng gương là của ông, nhưng ông không làm thế. Ông cắt một thứ tự hỏng ngay trước lá phiếu làm cho hai bên hòa, rồi ghép hai phần lại theo thứ tự ngược. Thứ tự mới mở đầu bằng phiếu chống và vẫn gồm những lá phiếu ấy. Đó cũng là một song ánh, và trong đó không có tấm gương nào.

*Nguồn: Marc van Leeuwen, "Some simple bijections involving lattice walks and ballot sequences", https://arxiv.org/abs/1010.4847*
