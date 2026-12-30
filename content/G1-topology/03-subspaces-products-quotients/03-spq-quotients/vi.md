---
title: Những địa điểm trở thành một
form: 2
quote: "Tôi gác hai trạm mà chỉ có một cái ghế. Xưa nay vẫn đủ ngồi."
by: "Viên hải quan duy nhất của vương quốc"
---

Có một vương quốc mà trên bản đồ thấy hai trạm hải quan, còn ngoài đời chỉ có một viên hải quan. Ông không hề phải làm việc quá sức. Trạm phía tây và trạm phía đông là cùng một trạm, nên khi ông ngồi xuống ở trạm này thì cũng là đã ngồi xuống ở trạm kia.

Ông Möbius ghim tấm bản đồ của vương quốc ấy lên tường. Bản đồ là một hình chữ nhật, mặt sau không có gì. "Ai ra ở phía đông thì vào lại ở phía tây, đúng độ cao ấy," cô bé Alice đọc lại lần nữa. Cô lần ngón tay đến biên giới phía đông, nhấc lên, rồi đặt xuống ở phía tây. Trên bản đồ, ngón tay vừa nhảy qua cả đất nước. Nhưng viên hải quan chỉ thấy một người khách, bước đúng một bước, qua một cánh cửa. Bên nào nói đúng?

Ông Möbius gỡ bản đồ xuống, mở lọ hồ dán, cuộn tờ giấy lại cho đến khi biên giới phía tây nằm đè lên biên giới phía đông. Giờ thì ngón tay cứ thế đi tiếp, chẳng phải nhảy. Không cần lối đi bí mật nào ở mặt sau.

![Hình 1. Hai mũi tên cho biết mép nào dán với mép nào. Dán xong chỉ còn một đường nối, và hai trạm hải quan là một.](figs/01-vi.svg)

Hồ dán quyết định những điểm nào được coi là một. Người làm toán viết điều đó là $x\sim y$. Tất cả các điểm được coi là một hợp thành một **lớp**, nói đủ là lớp tương đương. Một điểm ở giữa vương quốc đứng một mình trong lớp của nó, còn lớp của trạm hải quan có hai điểm trên bản đồ. Mỗi lớp là một điểm của thế giới mới. Thế giới ấy viết là $X/{\sim}$ và gọi là một **không gian thương** của $X$. Ánh xạ $q$ đưa mỗi điểm trên giấy về lớp của nó. $q$ không dời thứ gì đi đâu cả, chỉ nói cho bạn biết bạn đang ở đâu.

## Cái ao nằm trên biên giới

Có điểm thôi thì chưa thành một thế giới. Còn cần các tập mở, nơi ai ở trong cũng còn chút chỗ trống quanh mình. Ở biên giới phía đông của bản đồ có một nửa cái ao tròn. Oliver đặt ngón tay lên đó. "Trên bản đồ, nửa ao này mở," cậu nói. "Tới biên giới là hết giấy, mà ngoài giấy thì chẳng ai đòi chỗ được." Cây kéo đã dạy ta như vậy, và với tờ giấy thì đúng.

Còn trong vương quốc, nửa ao ấy có mở không? Hãy hỏi con ếch ngồi ngay trên biên giới. Sau khi dán, sau lưng ếch là phía tây, mà ở đó đất khô. Phía ấy ếch hết chỗ. Chỉ khi nửa ao còn lại nằm đúng chỗ ấy trên biên giới phía tây thì ếch mới bơi được về mọi phía.

![Hình 2. Bên trái là nửa cái ao: trong vương quốc, tập này không mở. Bên phải, hai nửa gặp nhau ở đường nối: cái ao này mở.](figs/02-vi.svg)

Vậy là có luật. Lấy một tập $V$ trong thế giới mới rồi tìm trên giấy tất cả những điểm đã làm nên tập ấy. Chúng hợp thành tập $q^{-1}(V)$. Nếu tập này mở trên giấy thì $V$ mở trong thế giới mới, nếu không thì không. Danh sách các tập $V$ như thế là **tô pô thương**.

Đó là danh sách dài nhất làm cho $q$ liên tục, nghĩa là tập mở nào của thế giới mới, dò lại trên giấy, cũng mở. Với không gian tích ta tìm danh sách ngắn nhất, còn ở đây ta lấy danh sách dài nhất. Chẳng phải ta đổi ý cho vui. Danh sách ngắn nhất chỉ có tập rỗng và cả vương quốc, và khi ấy không tập mở nào phân biệt được hai cư dân với nhau. Hồ chỉ nên dán những gì cần dán, đừng làm gì hơn.

Cũng có khi người ta dán rất thô bạo. Ông Möbius úp cả lọ hồ dán lên trục số. Mọi số nhỏ hơn 0 dính thành một điểm, đặt tên là "thấp". Mọi số còn lại, kể cả 0, dính thành một điểm, đặt tên là "cao". Thế giới mới có hai điểm, nên ta xét hết được mọi tập.

| Tập trong thế giới mới | Làm từ | Mở trên trục số? | Mở trong thế giới mới? |
|---|---|---|---|
| tập rỗng | không gì cả | có | có |
| thấp | $x<0$ | có | có |
| cao | $x\ge0$ | không, bên trái 0 hết chỗ | không |
| cả hai | cả trục số | có | có |

Đây chính là thế giới nhỏ trong tiệm kem, với "thấp" thay cho $a$ và "cao" thay cho $b$. Ai xin một lân cận của "cao" thì phải nhận luôn "thấp". Trục số hiền lành là thế, vậy mà đem dán lại ra một thế giới kỳ quặc.

## Sợi dây nhận lại điểm cuối

Bạn còn nhớ sợi dây mất điểm cuối mà ông Möbius đặt quanh chiếc vòng đồng. Sợi dây phủ chiếc vòng đúng một lượt mà vẫn không phải là bản sao của chiếc vòng: trên dây, 0 và $0{,}95$ ở hai đầu, còn trên vòng chúng là hàng xóm.

Bây giờ lấy một sợi dây còn đủ hai đầu, $[0;1]$, rồi chấm một giọt hồ dán vào 0 và 1. Một lân cận của điểm vừa dán phải có những gì? Phải có một chút đoạn đầu, vì 0 ở đó, và một chút đoạn cuối, vì 1 ở đó. Trên chiếc vòng cũng đúng như vậy. Sợi dây với giọt hồ dán ấy là một bản sao đúng của đường tròn, viết là $S^1$:

$$[0;1]/(0\sim1)\;\cong\;S^1$$

Dấu $\cong$ nói rằng hai bên đồng phôi: từng điểm khớp với từng điểm, từng tập mở khớp với từng tập mở. Chiếc đồng hồ làm việc này mỗi ngày. Trong bảng giờ, 0 và 12 là hai dòng. Trên mặt đồng hồ, chúng là một chỗ, và chưa ai từng thấy kim giờ nhảy cóc ở đó.

![Hình 3. Một lân cận của điểm vừa dán gồm một chút đoạn đầu và một chút đoạn cuối. Trên chiếc vòng, đó là một mảnh liền.](figs/03-vi.svg)

Làm sao biết chắc không có chỗ nào khác bị hỏng? Nhờ một quy tắc dùng được cho mọi không gian thương. Giả sử vương quốc cần một bản đồ thời tiết. Có người ghi nhiệt độ lên từng điểm của tờ giấy. Đó đã là nhiệt độ của vương quốc chưa? Chỉ khi biên giới phía tây và biên giới phía đông ghi cùng một số ở cùng một độ cao, nếu không thì viên hải quan phải vừa mặc áo ấm vừa cởi áo ấm. Hai bên khớp nhau thì nhiệt độ chuyển được xuống vương quốc. Nhiệt độ ấy mà liên tục trên giấy thì cũng liên tục trong vương quốc, khỏi phải chứng minh thêm, vì các tập mở của vương quốc được chọn bằng cách nhìn lên giấy.

Cuộc dạo chơi quanh vòng, $w(t)=(\cos2\pi t;\sin2\pi t)$, là một ánh xạ như thế: $w(t)$ là chỗ bạn đến sau khi đi được phần $t$ của một vòng. $w$ đưa 0 và 1 về cùng một chỗ, ngoài ra không cho hai điểm nào trùng nhau. Vậy từ sợi dây đã dán đến chiếc vòng có một ánh xạ liên tục, một đối một và phủ kín vòng. Chiều về cũng liên tục. Đó là nhờ sợi dây còn đủ hai đầu. Phần chứng minh phải đợi đến chương không gian compact, ở đây ta tạm công nhận.

## Bốn tờ giấy có mũi tên

Rồi ông Möbius cắt bốn tờ giấy bằng nhau và vẽ mũi tên lên các cạnh. Hai cạnh cùng màu thì dán vào nhau, sao cho hai mũi tên chỉ cùng một hướng. "Bốn tờ giấy y như nhau," ông nói, "mà ra bốn thế giới."

![Hình 4. Một tờ giấy, bốn cách vẽ mũi tên. Hai cạnh cùng màu được dán sao cho mũi tên trùng hướng. Cạnh màu xám để tự do.](figs/04-vi.svg)

Tờ thứ nhất là vương quốc của chúng ta, một **mặt trụ**. Trên tờ thứ hai, một mũi tên chỉ lên, mũi tên kia chỉ xuống. Phải xoắn tờ giấy nửa vòng thì hai mũi tên mới trùng hướng, và ta được **dải Möbius**. Ở tờ thứ ba, cả bốn cạnh đều có bạn. Hãy cuộn tờ giấy thành ống, rồi uốn ống cho hai đầu gặp nhau. Giấy thì nhàu, nhưng cao su thì làm được, và bạn cầm trên tay một **mặt xuyến**, lớp vỏ của chiếc bánh vòng. Cả bốn góc của tờ giấy đã thành một điểm duy nhất, vì hồ ở cạnh cam nối trái với phải, còn hồ ở cạnh xanh nối trên với dưới. Tờ thứ tư trông gần giống tờ thứ ba, chỉ khác một mũi tên quay ngược. Ta sẽ trở lại tờ này khi Oliver tìm ra lọ hồ dán.

![Hình 5. Bốn thế giới sau khi dán. Chai Klein buộc phải đi xuyên qua chính mình, vì căn phòng của ta không đủ chỗ: vòng đỏ đánh dấu nơi ấy.](figs/05-vi.svg)

Trước hết còn việc sơn phết. "Mỗi người một mặt," Alice nói, "thế là công bằng." Cô lấy màu xanh sơn mặt trước của dải Möbius, Oliver lấy màu cam sơn mặt sau. Hai đứa bắt đầu ở cùng một chỗ, lưng quay vào nhau, ở giữa là tờ giấy, rồi đi về hai hướng ngược nhau. Trên mặt trụ thì hai người sẽ không bao giờ chạm mặt. Không ai bước qua mép giấy. Vậy mà mới đi được nửa vòng, họ đã đứng mũi chạm mũi.

::: {.verse}
**Hai người thợ sơn**

| Cô sơn mặt trước màu xanh,
| Mặt sau cậu quét, rành rành chia đôi.
| Quay lưng mỗi đứa một nơi,
| Không hề lấn mép, sơn rồi lại đi.
| Nửa vòng, chẳng hiểu vì chi
| Hai đầu mũi chạm, lạ kỳ hay chưa!
| "Phần này của tớ, đừng bừa!"
| "Tớ đi một mạch, có lừa cậu đâu!"
| Lần theo mép giấy từ đầu:
| Chỉ riêng một mặt, có đâu trước sau!
:::

Một nửa tờ giấy vẫn còn trắng, mà chẳng ai biết nửa ấy phần ai. Ông Möbius bảo rằng một người thợ với một lon sơn cũng sơn hết được, chỉ cần đi hai vòng, không phải bước qua mép lần nào. Dải ấy chỉ có một mặt. Mép cũng chỉ có một: cho ngón tay chạy dọc theo mép, sau hai vòng bạn về lại chỗ cũ, và đã chạm hết những gì trông như hai mép.

![Hình 6. Ở trên là dải giấy trải phẳng: ra ở số 1 bên phải thì vào ở số 1 bên trái. Ở dưới, hai vòng của cây chổi được kéo thẳng thành một hàng. Hai người gặp nhau khi mỗi người đi được nửa vòng, và một nửa giấy còn trắng.](figs/06-vi.svg)

| Tờ giấy | Cách dán | Số mép còn lại | Số mặt để sơn |
|---|---|---:|---:|
| Mặt trụ | một cặp cạnh, mũi tên cùng hướng | 2 | 2 |
| Dải Möbius | một cặp cạnh, một mũi tên quay ngược | 1 | 1 |
| Mặt xuyến | hai cặp cạnh, cặp nào cũng cùng hướng | 0 | 2, trong và ngoài |
| Chai Klein | hai cặp cạnh, một mũi tên quay ngược | 0 | 1 |

Số mép là chuyện của riêng thế giới ấy. Số mặt thì phải đếm trong một căn phòng, theo bước chân người thợ sơn. Trên chai Klein, cô thợ cứ đi theo tờ giấy của mình, kể cả ở nơi ống chui qua vách của chính ống.

## Một thế giới không có chỗ đặt

Tờ thứ tư là **chai Klein**, và Oliver nhất định phải có một cái trước bữa tối. Cậu cuộn tờ giấy thành ống. Đến đây vẫn giống mặt xuyến. Nhưng bây giờ hai mũi tên ở hai đầu ống chạy ngược nhau, uốn cách nào cũng không trùng. Một đầu phải tìm đến đầu kia từ phía trong, mà muốn vào trong thì phải chui qua vách ống. Sau một giờ, cậu đã dùng hết tờ giấy, còn hồ dán thì dính đầy tóc.

Cậu chẳng làm sai gì cả. Người ta đã chứng minh rằng không ai đặt được chai Klein vào không gian ba chiều của chúng ta mà không để nó cắt chính mình. Chứng minh ấy quá dài cho cuốn sách này. Nhưng như vậy thì chai Klein còn là một thế giới không? Hãy xem một thế giới cần gì: các điểm và danh sách các tập mở. Tờ giấy có mũi tên cho ta cả hai. Không cần chờ hồ dán khô.

Thậm chí có một nơi đặt vừa chai Klein. Bạn hãy vẽ số tám lên giấy: nét bút phải cắt chính nó. Trong căn phòng thì chỉ cần nhấc một đoạn cao hơn đoạn kia một chút là hết cắt. Ống của chai Klein cũng làm như thế, với thêm một chiều nữa. Hãy cho mỗi điểm bốn số, ba số chỉ chỗ và một số chỉ giờ. Ở chỗ ống chui qua vách, ghi cho vách giờ 0, cho đoạn ống giờ 1. Vách và ống là một mặt liền, nên giờ không được nhảy: trước chỗ ấy giờ tăng từ từ dọc theo ống, qua chỗ ấy lại giảm dần. Khi đó không có hai điểm nào trùng cả bốn số.

![Hình 7. Số tám cắt chính mình trên giấy, còn trong căn phòng thì không. Trong bốn chiều, chai Klein cũng có lối thoát như thế.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ một cánh cửa ở hai nơi đến cái chai không có chỗ đặt.](figs/08-vi.svg)

Viên hải quan nói đúng. Bước nhảy nằm trên tờ giấy, chưa bao giờ nằm trong vương quốc. Trong lúc Oliver gội đầu, ông Möbius rửa chổi và hát cho lọ hồ nghe:

::: {.verse}
**Bài hát của lọ hồ**

| Bôi hồ lên hai mép,
| Ép vào, đếm một, hai.
| Hai điểm xưa hai ngả
| Thành một, chẳng riêng ai.
|
| Cái ao trên đường nối
| Phải đủ cả hai bên.
| Một nửa ao không mở,
| Nửa kia chớ bỏ quên.
|
| Mũi tên cùng một hướng,
| Được cái ống mà thôi.
| Quay một mũi tên lại,
| Mặt sau biến mất rồi.
:::

Bữa tối có món súp. Để súp khỏi nguội, giáo sư Abel úp cái bát thứ hai lên cái thứ nhất, miệng kề miệng. Ông Möbius ngắm hai cái bát lâu đến mức súp nguội mất. Từ đầu đến giờ ông chỉ dán một tờ giấy với chính nó. Còn nếu hai mép thuộc về hai vật khác nhau thì sao?

## Bí mật toán học

> **Tô pô thương:** cho $\sim$ là một quan hệ tương đương trên không gian $X$, và $q:X\to X/{\sim}$ đưa mỗi điểm về lớp của nó. Tập $V\subseteq X/{\sim}$ mở khi và chỉ khi $q^{-1}(V)$ mở trong $X$. Đây là tô pô mịn nhất làm cho $q$ liên tục.
>
> **Ánh xạ thương:** ánh xạ $f:X\to Y$ phủ hết $Y$, sao cho $V$ mở khi và chỉ khi $f^{-1}(V)$ mở. Khi đó $Y$ là không gian thương của $X$ trong đó các điểm có cùng ảnh được dán lại.
>
> **Ánh xạ đi ra từ không gian thương:** nếu $g:X\to Z$ liên tục và $g(x)=g(x')$ mỗi khi $x\sim x'$, thì có đúng một ánh xạ $h:X/{\sim}\to Z$ với $h\circ q=g$, và $h$ liên tục.
>
> **Cách nhận ra:** ánh xạ liên tục từ $X$ phủ hết $Y$ mà mở hoặc đóng thì là ánh xạ thương.
>
> **Thu gọn:** $X/A$ là không gian thương trong đó mọi điểm của $A$ là một điểm, ngoài ra không dán gì khác.

Cách đọc các ký hiệu: quan hệ tương đương là một cách "coi như một" theo đúng ba luật. Điểm nào cũng là một với chính nó, thứ tự hai điểm không quan trọng, và nếu $x$ là một với $y$, $y$ là một với $z$, thì $x$ là một với $z$. Tập $q^{-1}(V)$ gồm mọi điểm của $X$ được $q$ đưa vào $V$. Mịn nhất nghĩa là có nhiều tập mở nhất. Ánh xạ mở đưa tập mở thành tập mở, ánh xạ đóng đưa tập đóng thành tập đóng. Cách nhận ra ở trên đúng nhờ $f$ phủ hết $Y$: khi đó $f$ đưa $f^{-1}(V)$ về đúng $V$, không thừa không thiếu.

Tờ giấy có mũi tên viết được thành một từ. Bắt đầu ở góc dưới bên trái, đi một vòng ngược chiều kim đồng hồ. Gặp cạnh có mũi tên xuôi chiều đi thì viết $a$ hoặc $b$, gặp mũi tên ngược chiều thì viết $a^{-1}$ hoặc $b^{-1}$. Lấy $a$ cho màu xanh, $b$ cho màu cam, thì trong Hình 4 mặt xuyến là $a\,b\,a^{-1}b^{-1}$, chai Klein là $a\,b^{-1}a^{-1}b^{-1}$. Quay ngược cả hai mũi tên cam thì vẫn dán đúng như cũ, nhưng chai Klein bây giờ viết là $a\,b\,a^{-1}b$. Bạn có thể gặp chai Klein dưới cả hai tên. Từ $a\,b\,a\,b$ cho thế giới thứ năm, mặt phẳng xạ ảnh: cặp cạnh nào cũng có một mũi tên quay ngược, và mỗi điểm trên mép dán với điểm đối diện. Mặt này cũng không có chỗ đặt trong ba chiều.

Thu gọn là việc của sợi dây rút. Lấy một miếng vải tròn, rút sợi dây luồn quanh mép cho đến khi cả mép thành một điểm: đĩa tròn với đường tròn biên thu về một điểm là một mặt cầu, $D^2/S^1\cong S^2$. Ở đây $D^2$ là miếng vải, $S^1$ là mép vải, $S^2$ là lớp vỏ của quả bóng, còn số nhỏ cho biết số chiều.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Lớp | Hai trạm hải quan, một người | Nói rõ những điểm nào là một |
| Tô pô thương | Con ếch ngồi trên đường nối | Biết tập nào mở sau khi dán |
| Không gian thương $[0;1]/(0\sim1)$ | Số 0 và số 12 trên mặt đồng hồ | Làm đường tròn từ một sợi dây |
| Ánh xạ đi ra từ không gian thương | Bản đồ thời tiết | Tính trên giấy mà được kết quả cho thế giới mới |
| Mũi tên trên các cạnh | Bốn tờ giấy | Tả một thế giới mà không cần dựng lên |
| Dải Möbius | Hai người thợ sơn mũi chạm mũi | Nhớ rằng số mặt và số mép có thể đếm nhầm |
| Chai Klein | Hồ dán dính đầy tóc | Biết rằng một không gian không cần chỗ đặt |

## Thử nghĩ xem

1. Dán cả nửa trái của sợi dây $[0;1]$, tức là $[0;\frac12]$, thành một điểm, ngoài ra không dán gì. Bạn được thế giới nào?
2. Trên bản đồ của vương quốc, cho $x$ chạy từ 0 ở phía tây đến 1 ở phía đông, còn $y$ là độ cao. Biểu thức nào là nhiệt độ của vương quốc: $x$, $y$, hay $x(1-x)$?
3. Một cái ao nhỏ quanh điểm góc của mặt xuyến trông thế nào trên tờ giấy?

::: {.answers}
**Lời giải.** 1. Lại là một sợi dây. Nửa trái co lại thành điểm đầu của nửa phải. Một lân cận của điểm ấy có trọn nửa trái và một chút phần đi sau, và đó chính là một chút đoạn đầu của sợi dây mới. 2. Biểu thức thứ hai và thứ ba. Với $x$ thì viên hải quan vừa ở 0 độ vừa ở 1 độ. Độ cao $y$ như nhau ở hai biên giới, còn $x(1-x)$ bằng 0 ở cả hai. 3. Là bốn phần tư cái ao, mỗi góc tờ giấy một phần. Thiếu một phần thì con ếch ngồi ở điểm góc sẽ hết chỗ về phía ấy.
:::

## Ghi chú lịch sử

**Hai người tìm ra, một cái tên.** Năm 1858, hai nhà toán học người Đức tìm ra dải giấy một mặt gần như cùng lúc, độc lập với nhau. Một người là Johann Benedict Listing, người kia là August Ferdinand Möbius. Tiểu sử của Möbius trong kho tư liệu MacTutor viết rằng tính theo ngày tìm ra hay ngày công bố thì Listing cũng là người đi trước. Möbius có tả dải ấy trong một bản khảo cứu gửi Viện Hàn lâm Khoa học ở Paris, và mãi sau khi ông mất người ta mới tìm thấy bản ấy. Vậy mà dải giấy mang tên ông. Hai cái tên đều có thể dán lên đó, nhưng hồ chỉ dính một.

*Nguồn: MacTutor History of Mathematics, "August Ferdinand Möbius" và "Johann Benedict Listing".*

**Dải Möbius bằng đá.** Một biệt thự La Mã ở Sentinum, nước Ý, có bức tranh ghép đá được xác định vào khoảng năm 200 đến năm 250. Tranh vẽ Aion, vị thần của thời gian vĩnh cửu, đứng trong một chiếc vòng mang các cung hoàng đạo. Năm 2016, Julyan Cartwright và Diego González lần theo chiếc vòng ấy thật kỹ. Từ bàn chân của Aion đi theo một chiều, ta lên đến phía trên đầu thần ở mặt ngoài của vòng. Đi theo chiều kia, ta cũng đến đó, nhưng ở mặt trong. Vậy chiếc vòng là một dải Möbius, có trước ông Möbius chừng một nghìn sáu trăm năm. Bức tranh hiện ở bảo tàng Glyptothek, thành phố Munich.

*Nguồn: J. H. E. Cartwright và D. L. González, "Möbius strips before Möbius: topological hints in ancient representations", arXiv 1609.07779, 2016.*
