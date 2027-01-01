---
title: Ném vào người gần nhất
form: 2
quote: "Xưa nay ai ném trúng tôi cũng đều có ý tốt cả."
by: "Giáo sư Abel, đầu đội chiếc mũ sũng nước"
---

Tờ giấy dán trên thùng viết cho những người thích được dặn hai lần. *Năm người cùng chơi. Mỗi người cầm một miếng mút và đứng đâu tùy ý. Khi chuông reo, và không phải trước khi chuông reo, tất cả cùng ném một lúc. Ai cũng ném vào người đứng gần mình nhất, và không ném vào người nào khác. Xong xuôi, ai còn khô thì đi pha trà.*

Mỗi miếng mút to bằng cái gối và mềm như cháo, nên không ai ném trượt được. Để người nào cũng có đúng một người gần mình nhất, bác thủy thủ cầm sợi dây đi đo một lượt. Hễ hai khoảng cách bằng nhau thì phải có người xê dịch một chút. Vậy là cuối cùng **mọi khoảng cách đều khác nhau**, và luật chơi chỉ có chừng ấy.

Năm người chơi là Alice, Oliver, giáo sư, bác thủy thủ và con mèo Euclid. Euclid ngồi trên một chiếc hộp, trước mặt đặt sẵn miếng mút. Đến lúc, con mèo sẽ đẩy nó rơi về đúng hướng. Khoảng cách được đếm bằng bước chân.

![Hình 1. Sàn nhà nhìn từ trên xuống, mỗi ô vuông dài một bước. Ai sẽ ném vào ai?](figs/01-vi.svg)

Chẳng ai thích pha trà cho cả năm người, mà nếu ai cũng ướt thì không ai phải pha. Liệu năm người có cách đứng nào để ai cũng bị ném trúng không? Muốn thử, bạn hãy đặt năm đồng xu lên bàn, đo bằng một dải giấy, rồi từ mỗi đồng xu đặt một que diêm chỉ về đồng xu gần nó nhất. Sau đó hãy tìm xem có đồng xu nào không được que diêm nào chỉ tới.

## Oliver xếp một vòng tròn

Năm miếng mút, năm người, Oliver bảo, vậy mỗi người phải trúng đúng một lần. Cậu nghĩ đến một vòng tròn. Mèo ném Alice, Alice ném cậu, cậu ném giáo sư, giáo sư ném bác thủy thủ, rồi bác thủy thủ ném mèo. Cậu xếp chỗ cho từng người rất cẩn thận, và bốn cú ném đầu của vòng tròn đã đúng như ý.

| Người ném | Ném vào | Khoảng cách, tính bằng bước |
|---|---|---:|
| con mèo | Alice | 5,4 |
| Alice | Oliver | 4,1 |
| Oliver | giáo sư | 3,2 |
| giáo sư | bác thủy thủ | 2,0 |
| bác thủy thủ | giáo sư, chứ không phải con mèo | 2,0 |

![Hình 2. Năm cú ném. Mũi tên đi từ mỗi người đến người gần nhất. Không có mũi tên nào đến chỗ con mèo.](figs/02-vi.svg)

Các khoảng cách tính được từ những ô vuông trên sàn. Từ con mèo đến Alice là $5$ bước sang phải và $2$ bước lên trên, mà $\sqrt{5^2+2^2}=\sqrt{29}$ vào khoảng $5{,}4$. Hàng cuối của bảng là chỗ kế hoạch đổ vỡ. Lẽ ra bác thủy thủ phải ném con mèo, nhưng mèo ở cách bác mười hai bước, còn giáo sư chỉ cách hai bước.

Đây không phải chuyện xui. Con mèo ném Alice, vậy mà Alice lại ném Oliver. Nghĩa là với Alice, Oliver ở gần hơn con mèo, và $4{,}1$ nhỏ hơn $5{,}4$. Cứ như thế, mỗi cú ném trong chuỗi đều ngắn hơn cú trước. Nếu năm cú ném nối thành vòng tròn thì đi hết vòng ta gặp lại cú đầu tiên, và cú ấy phải ngắn hơn chính nó. Vậy năm cú ném không bao giờ nối thành một vòng.

Oliver bèn bê con mèo cùng cả chiếc hộp sang phía bên kia bác thủy thủ, cách bác một bước. Bây giờ bác và con mèo ném trúng nhau, nhưng lại chẳng còn ai ném Alice. Mà câu hỏi thì vẫn chưa xong. Không cần một vòng năm người, ai cũng vẫn có thể trúng đúng một lần: chẳng hạn hai người ném trúng nhau, còn ba người kia ném vòng quanh. Cách đứng trên sàn thì vô hạn, Oliver làm sao thử hết.

## Hai người gần nhau nhất

Nên hỏi ai trước? Alice không lần theo ai từ cú ném này sang cú ném khác nữa. Cô hỏi khoảng cách ngắn nhất trong tất cả. Giữa năm người có mười khoảng cách, nên phải có khoảng cách ngắn nhất, và chỉ có một, vì chúng đều khác nhau. Ở đây đó là khoảng cách giữa giáo sư và bác thủy thủ.

Hai người ấy chắc chắn ném vào nhau, dù những người khác đứng đâu đi nữa. Bởi vì không ai gần giáo sư hơn bác thủy thủ, và cũng không ai gần bác thủy thủ hơn giáo sư. Thế là hai trong năm miếng mút đã có chủ. Giờ thì hoặc có người khác ném vào một trong hai người ấy, hoặc không có ai.

**Trường hợp một: có người khác ném vào một trong hai người ấy.** Khi đó ít nhất ba miếng mút bay về phía họ. Vậy ba người kia nhận nhiều nhất hai miếng. Thế thì trong ba người ấy có một người khô. Hình 2 chính là trường hợp này, vì Oliver ném giáo sư.

**Trường hợp hai: không ai khác ném vào hai người ấy.** Khi đó cứ mời hai người ra khỏi phòng. Với ba người còn lại thì chẳng có gì thay đổi, vì đằng nào họ cũng chỉ ném lẫn nhau. Trong ba người này lại có một khoảng cách ngắn nhất. Hai người ở hai đầu khoảng cách ấy ném trúng nhau, và người thứ ba ném vào một trong hai. Chẳng còn ai để ném người thứ ba. Người ấy khô.

![Hình 3. Trường hợp hai. P và Q chỉ ném lẫn nhau, còn ba người kia là một câu đố nhỏ cùng loại. T còn khô.](figs/03-vi.svg)

Như vậy, hễ có năm người thì luôn có người còn khô, họ đứng đâu cũng thế, miễn là mọi khoảng cách đều khác nhau. Với bảy người cũng dùng đúng bước ấy. Ở trường hợp một, năm người kia chia nhau nhiều nhất bốn miếng mút. Ở trường hợp hai, hai người đi ra, còn lại năm, mà chuyện của năm người thì ta vừa biết xong.

| Số người | Có người khác ném vào hai người ấy | Không ai khác ném vào hai người ấy |
|---:|---|---|
| 3 | luôn thế, và người thứ ba khô | không xảy ra |
| 5 | còn 3 người, nhiều nhất 2 miếng mút | còn 3 người, vẫn câu hỏi cũ |
| 7 | còn 5 người, nhiều nhất 4 miếng mút | còn 5 người, vẫn câu hỏi cũ |
| $n$ lẻ | còn $n-2$ người, nhiều nhất $n-3$ miếng mút | còn $n-2$ người, vẫn câu hỏi cũ |

Từ một số lẻ bất kỳ, cứ mỗi lần bớt hai thì cuối cùng sẽ về đến $3$. Cách chứng minh một điều cho một số bằng cách dựa vào những số nhỏ hơn gọi là **quy nạp**. Phép chứng minh này cho biết có người khô. Nó không cho biết đó là ai, vì điều ấy còn tùy mọi người đứng ở đâu.

::: {.verse}
**Khoảng cách ngắn nhất**

| Hai người gần nhất, trước sau
| Cũng là ném trúng vào nhau ướt nhòa.
| Nếu còn ai ném từ xa,
| Mút cho kẻ khác thế là thiếu ngay.
| Bằng không, cặp ấy chia tay
| Ra ngoài. Số lẻ còn đây, tiếp hoài,
| Hỏi đi hỏi lại một bài,
| Thế nào cũng có một ai khô người.
:::

## Khi ai cũng ướt

Với sáu người thì điều vừa nói không còn đúng. Hãy để họ đứng thành ba cặp, hai người trong một cặp ở sát nhau, cặp nọ cách xa cặp kia. Khi đó hai người trong mỗi cặp ném trúng nhau, và cả sáu đều ướt. Phép chứng minh cứ mời từng cặp ra khỏi phòng, và cuối cùng chẳng còn ai lẻ lại.

![Hình 4. Sáu người đứng thành ba cặp. Ai cũng ném và ai cũng bị ném trúng.](figs/04-vi.svg)

Luật về khoảng cách cũng không thể bỏ. Cho ba người đứng ở ba đỉnh của một tam giác có ba cạnh bằng nhau. Bây giờ mỗi người có hai người cùng gần mình nhất, và được chọn. Nếu ai cũng chọn người đứng bên phải mình thì cả ba đều ướt, dù ba là số lẻ.

## Bảy cái chốt và một sợi dây

Chơi xong thì phải treo mút lên cho khô. Trên bức tường cạnh cột buồm có bảy cái chốt gỗ: ba cái ở ba đỉnh của một tam giác, ba cái ở giữa ba cạnh, và một cái nằm bên trong, đúng chỗ ba đường nối từ đỉnh đến giữa cạnh đối diện gặp nhau. Bác thủy thủ muốn căng một sợi dây thẳng chạm đúng hai cái chốt. Nhưng mấy lần đầu bác căng, sợi dây nào cũng vướng một cái chốt thứ ba.

![Hình 5. Bảy cái chốt. Sáu đường thẳng đi qua ba chốt. Ba đường nét đứt đi qua đúng hai chốt.](figs/05-vi.svg)

Trên bức tường này có ba đường như bác muốn. Nhưng với mọi bức tường có hữu hạn chốt, miễn là các chốt không cùng nằm trên một đường thẳng, có phải lúc nào cũng có một đường như thế không? Hai cái chốt gần nhau nhất chẳng giúp được gì. Trên bức tường này, đó là cái chốt bên trong và cái chốt ở giữa cạnh dưới, mà đường thẳng qua hai chốt ấy lại đi tiếp lên đỉnh trên cùng.

Phải dùng một khoảng cách khác. Hãy đo từ một cái chốt đến một đường thẳng, lần lượt với mỗi đường đi qua ít nhất hai chốt và với mỗi chốt không nằm trên đường ấy. Có hữu hạn khoảng cách như vậy, và có ít nhất một, vì các chốt không cùng nằm trên một đường thẳng. Lấy một khoảng cách ngắn nhất, từ chốt $P$ đến đường thẳng $g$. Khi đó $g$ đi qua đúng hai chốt.

Thật vậy, giả sử trên $g$ có ít nhất ba cái chốt. Gọi $F$ là điểm của $g$ gần $P$ nhất, tức là chân đường vuông góc hạ từ $P$ xuống $g$. Khi đó $PF$ chính là khoảng cách ngắn nhất ta vừa lấy. Trong các chốt trên $g$ có hai chốt nằm cùng một phía của $F$, hoặc một chốt nằm đúng tại $F$. Trong hai chốt ấy, gọi chốt ở xa $F$ hơn là $C$, chốt kia là $B$.

Giờ hãy nhìn đường xiên đi qua $P$ và $C$. Đường này cũng đi qua ít nhất hai chốt, nên các khoảng cách đến nó cũng được tính. Chốt $B$ không nằm trên đường xiên, vì đường xiên chỉ gặp $g$ tại $C$. Từ $B$ kẻ vuông góc sang đường xiên, ta được một tam giác nhỏ có góc vuông. Tam giác lớn $PFC$ vuông tại $F$. Hai tam giác có chung góc ở $C$, vậy chúng cùng hình dạng, tức là đồng dạng.

Tam giác nào lớn hơn? Hãy so hai cạnh huyền: $BC$ ở tam giác nhỏ, $PC$ ở tam giác lớn. Mà $BC$ không dài hơn $FC$, và $FC$ ngắn hơn $PC$. Vậy mỗi cạnh của tam giác nhỏ đều ngắn hơn cạnh tương ứng của tam giác lớn. Thành ra $B$ gần đường xiên hơn là $P$ gần $g$. Thế mà ta đã lấy khoảng cách ngắn nhất rồi. Do đó $g$ chỉ có hai chốt.

![Hình 6. Giả sử đường g có ba chốt A, B và C. Khi đó đoạn ngắn nét đậm kẻ từ B sẽ nhỏ hơn khoảng cách từ P đến F. Chốt A ở phía bên kia không cần dùng đến.](figs/06-vi.svg)

Nếu có vô hạn chốt thì điều này có thể sai. Lấy mọi giao điểm trên một tờ giấy kẻ ô vô tận. Đường thẳng qua hai giao điểm bao giờ cũng gặp giao điểm thứ ba: từ điểm thứ hai cứ đi tiếp một đoạn đúng bằng đoạn vừa đi. Và ở đây không có khoảng cách ngắn nhất. Từ một giao điểm, hãy kẻ đường thẳng đến giao điểm ở bên phải một ô và lên trên $10$ ô, rồi $100$ ô, rồi $1000$ ô. Ngay phía trên chỗ xuất phát có một giao điểm. Đường thứ nhất cách điểm ấy chưa đầy một phần mười ô, đường thứ hai chưa đầy một phần trăm, đường thứ ba chưa đầy một phần nghìn. Vì vậy phép chứng minh vấp ngay ở bước đầu.

## Con đường đã đi

![Hình 7. Từ khoảng cách ngắn nhất đến người còn khô.](figs/07-vi.svg)

Loại câu đố này có hữu hạn điểm và một câu hỏi về xa gần. Khi đó khoảng cách ngắn nhất rất đáng hỏi. Nếu khoảng cách đầu tiên ta thử chẳng cho biết gì, như với mấy cái chốt, thì hãy tìm một khoảng cách khác.

Lúc chuông reo, mọi người đã về lại chỗ cũ như ở Hình 2, nên con mèo phải đi pha trà, và việc ấy khá lâu. Trong lúc chờ, bác thủy thủ kể về con tàu cuối cùng của bác. Tàu có hai cánh buồm hình vuông, một cánh mỗi cạnh dài $30$ gang tay, một cánh mỗi cạnh dài $8$ gang. Khi buồm đã cũ, bác đem cắt ra làm võng. Mỗi chiếc võng tốn $241$ ô vải, ô nào cũng dài một gang và rộng một gang, và hai cánh buồm cho vừa đúng bốn chiếc võng. Sao lại không thừa mảnh nào? Và bốn là một số chính phương, đó có phải chuyện tình cờ không?

## Bí mật toán học

> **Người còn khô.** Cho $n$ là số lẻ, $n\ge3$. Nếu $n$ người đứng sao cho mọi khoảng cách giữa hai người đều khác nhau, và ai cũng ném vào người gần mình nhất, thì có người không bị ném trúng.
>
> **Vì sao.** Hai người có khoảng cách ngắn nhất ném trúng nhau. Nếu có người khác ném vào một trong hai, thì
>
> $$n-2 \text{ người còn lại nhận nhiều nhất } n-3 \text{ miếng}.$$
>
> Nếu không, hãy bỏ hai người ấy ra. Câu hỏi vẫn như cũ cho $n-2$ người, và khi còn $3$ người thì có lời đáp.
>
> **Đường thẳng qua đúng hai chốt.** Nếu hữu hạn điểm không cùng nằm trên một đường thẳng thì có một đường thẳng đi qua đúng hai điểm trong số đó. Hãy lấy khoảng cách ngắn nhất từ một điểm trong số đó đến một đường thẳng qua những điểm khác. Đường thẳng ấy đi qua đúng hai điểm.

Cách đọc các ký hiệu: $n$ là số người, và cũng là số miếng mút. Ở trường hợp một, ít nhất ba miếng bay về phía hai người gần nhau nhất, nên còn lại nhiều nhất $n-3$ miếng. Số lẻ bớt đi $2$ vẫn là số lẻ, vì thế ta luôn về đến $3$ mà không bao giờ về $2$.

## Sổ tay của Alice

| Tôi hỏi cái gì | Nhờ đó tôi biết | Cẩn thận |
|---|---|---|
| Khoảng cách ngắn nhất giữa hai người | Hai người ấy ném trúng nhau | Mọi khoảng cách phải khác nhau |
| Những người khác có ném vào hai người ấy không | Nếu có, hai người ấy nhận ít nhất ba miếng. Nếu không, câu đố nhỏ lại | Số người phải là số lẻ |
| Khoảng cách ngắn nhất từ một chốt đến một đường thẳng | Một đường thẳng qua đúng hai chốt | Số chốt hữu hạn, và không cùng nằm trên một đường thẳng |
| Hai cái chốt gần nhau nhất | Không giúp gì cho việc căng dây | Không phải cứ cực hạn là dùng được |

## Thử nghĩ xem

1. Bốn người đứng ở bốn đỉnh của một hình chữ nhật dài và hẹp, rồi mỗi người nhích đi một chút để mọi khoảng cách đều khác nhau. Ai ném vào ai? Có người nào khô không?
2. Bảy người đứng sao cho mọi khoảng cách đều khác nhau. Từ một người, hãy đi sang người bị người ấy ném, từ đó lại sang người mà người này ném, cứ thế mãi. Vì sao cuối cùng ta luôn gặp hai người ném trúng nhau?
3. Chấm bốn đỉnh và tâm của một hình vuông lên giấy. Có bao nhiêu đường thẳng đi qua ít nhất hai trong năm điểm ấy? Bao nhiêu đường đi qua đúng hai điểm?

::: {.answers}
**Lời giải.** 1. Hai người ở mỗi cạnh ngắn ném trúng nhau, vì nhích rất ít nên các cạnh dài vẫn dài hơn. Không ai khô cả. Bốn là số chẵn, nên điều này không trái với phép chứng minh. 2. Trong một chuỗi như thế, chừng nào chưa có ai ném trả lại thì mỗi cú ném ngắn hơn cú trước. Chỉ có hữu hạn khoảng cách nên không thể ngắn lại mãi, vậy đến một chỗ nào đó phải có người ném trả lại. Từ đây có thêm một phép chứng minh cho chuyện ném mút. Nếu cả bảy người đều bị ném trúng thì mỗi người trúng đúng một lần, và khi ấy họ chia hết thành những cặp ném trúng nhau. Nhưng bảy người thì không chia thành cặp được. 3. Sáu đường. Bốn cạnh, mỗi cạnh đi qua đúng hai điểm. Hai đường chéo, mỗi đường đi qua ba điểm: hai đỉnh và tâm.
:::

## Ghi chú lịch sử

**Câu hỏi chờ bốn mươi năm.** Năm 1893, James Joseph Sylvester đăng một bài toán trên tờ *Educational Times*. Ông yêu cầu chứng minh rằng không thể xếp hữu hạn điểm sao cho đường thẳng qua hai điểm bất kỳ trong số đó đều đi qua một điểm thứ ba, trừ khi tất cả cùng nằm trên một đường thẳng. Năm 1933, trong lúc đọc một cuốn sách của Hilbert và Cohn-Vossen, Paul Erdős cũng đoán ra điều ấy. Ông không chứng minh được, bèn kể cho Tibor Gallai, và Gallai sớm tìm ra một cách chứng minh. Khoảng mười năm sau, L. M. Kelly nhận ra rằng câu hỏi này không mới. Chính ông cũng tìm ra phép chứng minh rất ngắn bằng khoảng cách, tức là phép chứng minh kể trong truyện này.

*Nguồn: J. J. O'Connor và E. F. Robertson, MacTutor History of Mathematics, "Tibor Gallai"; về phép chứng minh của Kelly: Eric W. Weisstein, MathWorld, "Sylvester-Gallai Theorem"; đều mở ngày 1 tháng 1 năm 2027.*
