---
title: Lấy điểm nào cũng được
form: 2
quote: "Tôi đo hết cả cánh đồng rồi, mà từ đầu đến cuối tôi chỉ ngồi."
by: "Oliver, nói với người của Sở Đường Bộ"
---

Bà Rood đang tìm chỗ sâu nhất trong dải thứ tư, còn Oliver đang tìm chỗ ngồi. Cậu tìm được trước. "Ta thử trên cánh đồng cũ đi," cậu nói. "Ở đó mình biết phải ra số nào." Rồi cậu cầm theo một cái đệm, một chiếc bánh kẹp và cây sào đo, đi dọc con đường từ phía cổng.

Cánh đồng vẫn còn cọc chia thành năm dải, mỗi dải $20$ mét. Trong mỗi dải Oliver ngồi xuống một lần, thích ngồi đâu thì ngồi, và đo chiều sâu ở đúng chỗ ấy. Lần đầu là cạnh một bụi cây gai, cách cổng $14$ mét, lần cuối là dưới một gốc cây ở mét thứ $88$. Chỗ được chọn như thế, mỗi dải một chỗ, gọi là **điểm chọn**. Để tính diện tích một dải, cậu lấy chiều sâu ở điểm chọn nhân với bề rộng.

| Dải | 0 đến 20 | 20 đến 40 | 40 đến 60 | 60 đến 80 | 80 đến 100 |
|---|---:|---:|---:|---:|---:|
| Oliver ngồi ở | 14 | 37 | 52 | 75 | 88 |
| Chiều sâu ở đó | 21,96 | 33,69 | 47,04 | 76,25 | 97,44 |
| Nhân với 20 | 439,2 | 673,8 | 940,8 | 1525 | 1948,8 |

Cộng lại được $5527{,}6$ mét vuông. Một tổng như thế gọi là **tổng Riemann**, theo tên Bernhard Riemann. Diện tích đúng, tức tích phân của chiều sâu, là $5333\frac13$. Bà Rood nhìn hai con số một lúc, rồi nhìn sang cái đệm.

![Hình 1. Mỗi dải một chỗ ngồi. Hình chữ nhật trên một dải sâu bằng cánh đồng ở chỗ ngồi, nên một phần của nó lấn ra sông, còn một phần đất khác thì bị bỏ sót.](figs/01-vi.svg)

## Vì sao cậu không sai nhiều được

Ta xét riêng một dải. Ván của Alice sâu bằng chỗ nông nhất trong dải, vải của bà Rood sâu bằng chỗ sâu nhất. Oliver ngồi ở đâu thì chỗ ấy cũng không nông hơn chỗ nông nhất và không sâu hơn chỗ sâu nhất. Vậy hình chữ nhật của cậu không bao giờ nhỏ hơn tấm ván, cũng không bao giờ lớn hơn tấm vải. Dải nào cũng thế, nên các tổng cũng thế:

$$4400\le5527{,}6\le6400.$$

![Hình 2. Một dải với ba chỗ ngồi. Hình chữ nhật nào trong ba hình cũng nằm giữa ván và vải.](figs/02-vi.svg)

Diện tích đúng cũng nằm giữa ván và vải. Vậy số của Oliver và số đúng ở chung một căn phòng, nên không thể cách nhau quá bề ngang căn phòng. Bề ngang ấy là phần còn ngờ, ở đây là $2000$ mét vuông. Dải hẹp lại thì phòng cũng hẹp lại, còn cậu vẫn được ngồi ở chỗ mình thích.

| Số dải bằng nhau | 5 | 50 | 500 |
|---|---:|---:|---:|
| Ván, luôn ở đầu trái | 4400 | 5234 | 5323,34 |
| Luôn ở chính giữa | 5300 | 5333 | 5333,33 |
| Vải, luôn ở đầu phải | 6400 | 5434 | 5343,34 |

Với $500$ dải thì chọn chỗ ngồi kiểu gì cũng được một số nằm giữa $5323{,}34$ và $5343{,}34$. Trong ba cách ngồi ở bảng này thì ngồi chính giữa là tốt nhất, vì phần thiếu ở bên này gần như được bù bằng phần thừa ở bên kia.

## Một nghìn cái cọc

Người của Sở Đường Bộ nghe nói nhiều dải thì tốt. Sáng hôm sau trên cánh đồng có một nghìn lẻ hai cái cọc. Một nghìn lẻ một cái đứng trong mười mét đầu, cách nhau một xentimét, vì ở đó ông nhìn thấy chúng từ cửa sổ. Cái cuối cùng đứng tận đầu kia.

Oliver có một nghìn chỗ ngồi chẳng rộng hơn ngón tay cái là mấy, rồi đến một dải duy nhất rộng $90$ mét. Nếu cậu ngồi ở đầu dải thì chiều sâu là $21$ mét, và dải ấy được tính $1890$ mét vuông. Nếu cậu ngồi ở cuối dải thì đất sâu $120$ mét, và vẫn dải ấy được tính $10\,800$. Một nghìn dải hẹp chẳng giúp được gì. Cộng hết chúng lại cũng chỉ được khoảng $203$ mét vuông.

![Hình 3. Một nghìn dải hẹp và một dải rộng. Trong dải rộng, chọn chỗ ngồi nào thì ra số ấy, từ 1890 đến 10 800 mét vuông.](figs/03-vi.svg)

Vậy chỉ riêng số cọc thì chẳng nói lên điều gì. Điều đáng hỏi là bề rộng của dải **rộng nhất**. Độ mịn là bề rộng của dải rộng nhất; số ấy càng nhỏ, hàng cọc càng mịn. Cái rây cũng thế: bột mịn đến đâu là do lỗ to nhất của rây.

Với cánh đồng này ta thấy ngay độ mịn làm được gì. Các mẩu thừa giữa ván và vải xếp vừa cái thùng của Oliver, vì chiều sâu không lúc nào giảm. Nếu các dải rộng hẹp khác nhau thì thùng phải rộng bằng dải rộng nhất, còn chiều cao là $120-20=100$ mét. Vậy với mọi hàng cọc và mọi chỗ ngồi,

$$\text{sai số nhiều nhất là }100\cdot\text{độ mịn}.$$

Nếu độ mịn nhỏ hơn một xentimét thì tổng của Oliver sai chưa tới một mét vuông, dù cọc cắm lệch lạc thế nào và dù cậu ngồi ở đâu.

![Hình 4. Các dải rộng hẹp khác nhau. Mẩu thừa xếp vừa một cái thùng rộng bằng dải rộng nhất.](figs/04-vi.svg)

## Trên mảnh đất bất kỳ

"Còn mấy mô đất ở hạ lưu thì sao?" bà Rood hỏi. "Chúng cứ lên rồi xuống. Làm gì có một cái thùng chung."

Với những mô đất ấy Alice cần hai điều. Mảnh đất phải có tích phân, nghĩa là thắng cược được ở đó: cho trước độ chênh nào cũng có một hàng cọc tốt, vải nhiều hơn ván chưa tới chừng ấy. Và phải có một chiều sâu lớn nhất. Cô chỉ cho mọi người thấy trên khu vườn của ông chủ cối xay, dài $60$ mét và không chỗ nào sâu quá $9$ mét.

Lấy độ chênh là $20$ mét vuông. Một hàng cọc tốt cho độ chênh ấy là hàng cọc cắm từng mét một. Hàng này có $60$ dải. Khu vườn cần hai cái thùng, một cho lúc lên, một cho lúc xuống, thùng nào cũng cao $9$ mét và rộng một mét. Vậy phần còn ngờ giữa ván và vải của hàng này là $2\cdot9\cdot1=18$ mét vuông. Ta cố định hàng cọc này. Không kể hai đầu thì có $59$ cọc nằm bên trong khu vườn.

Bây giờ Oliver cứ đến với một hàng cọc khác, không đều, với những chỗ ngồi của riêng cậu, miễn là các dải hẹp. Phần lớn các dải của cậu nằm trọn trong một dải của hàng cọc tốt. Ở đó chiều sâu cậu đo nằm giữa ván tốt và vải tốt, nên có bao nhiêu hình chữ nhật của cậu nằm ở đó thì cộng lại cũng vẫn ở giữa, không làm sai thêm. Chỉ dải nào có một cọc tốt ở bên trong mới có thể khác, vì dải ấy vắt qua hai dải tốt. Có nhiều nhất $59$ dải như thế, mỗi cọc tốt một dải. Trong mỗi dải ấy cậu sai nhiều nhất là $9$ mét nhân với bề rộng của dải.

![Hình 5. Hàng cọc tốt là những cọc dài, hàng cọc của Oliver là những cọc ngắn. Chỉ những dải chứa một cọc dài, tô màu đỏ, mới có thể sai nhiều hơn. Hình này chỉ vẽ năm cọc tốt, còn hàng cọc trong truyện có 59 cọc.](figs/05-vi.svg)

Nếu dải nào của cậu cũng rộng không quá $3$ milimét thì tất cả những dải ấy cộng lại làm sai thêm nhiều nhất $59\cdot9\cdot0{,}003=1{,}593$ mét vuông. Vậy tổng của cậu lớn hơn vải tốt nhiều nhất chừng ấy, hoặc nhỏ hơn ván tốt nhiều nhất chừng ấy. Diện tích đúng nằm giữa ván tốt và vải tốt, mà hai số này cách nhau $18$. Vậy tổng của cậu lệch với diện tích đúng nhiều nhất $18+1{,}593$, nhỏ hơn $20$.

Thứ tự các bước là điều quan trọng. Trước hết chọn hàng cọc tốt, và khi ấy số cọc tốt đã định rồi. Sau đó mới hỏi dải của Oliver phải hẹp đến đâu. Cậu có bao nhiêu dải cũng được, vì chỉ phải tính những dải có cọc tốt ở bên trong, mà những dải ấy không bao giờ quá $59$.

Vậy với mọi mảnh đất có tích phân, **hàng cọc nào có độ mịn đủ nhỏ, với chỗ ngồi nào cũng được, đều cho tổng gần tích phân tùy ý.** Bà Rood cất đi bản danh sách dài những chỗ sâu nhất.

![Hình 6. Hai trăm tổng với chỗ ngồi lấy ngẫu nhiên, số dải bằng nhau tăng dần. Tất cả nằm giữa ván và vải, và căn phòng cứ hẹp lại.](figs/06-vi.svg)

::: {.verse}
**Chỗ Oliver ngồi**

| Dải này cạnh bụi gai non,
| dải kia gốc mát, dải còn cỏ tơ.
| Ngồi đâu cũng chẳng vu vơ,
| ván thì chặn trước, vải chờ chặn sau.
|
| Nghìn cây cọc đóng kề nhau
| mà chừa dải rộng, đo đâu cũng sai.
| Thu cho hẹp dải rộng dài,
| rồi ngồi đâu cũng chẳng sai bao nhiêu.
:::

## Con đường đã đi

![Hình 7. Khởi đầu là mảnh đất có tích phân. Bước cuối cùng cần cả hàng cọc tốt lẫn độ mịn nhỏ.](figs/07-vi.svg)

Oliver cứ ngồi như thế mà đi hết một quãng sông, và hai ngày thì xong bảy mô đất. Đến chỗ cuối cùng trong danh sách của Sở Đường Bộ thì có chuyện lạ. Cậu đo ở đó với độ mịn rất nhỏ, và tổng của cậu bằng $0$. Alice đo đúng những dải ấy, với những chỗ ngồi khác, thì được diện tích của cả mảnh đất, đến tận hàng rào. Họ chia dải hẹp hơn rồi đo lại, và vẫn thế: cậu chẳng được gì, còn cô được tất cả. Đó là cánh đồng kiểu gì vậy?

## Bí mật toán học

> **Tổng Riemann.** Cho phân hoạch $P$ là $a=x_0<x_1<\dots<x_n=b$, và với mỗi $k$ cho một điểm $t_k$ thuộc $[x_{k-1};x_k]$. Khi đó
>
> $$S(f,P,t)=\sum_{k=1}^n f(t_k)\,(x_k-x_{k-1}).$$
>
> Luôn có $L(f,P)\le S(f,P,t)\le U(f,P)$.
>
> **Định lý.** Cho $f$ bị chặn trên $[a;b]$. Khi đó $f$ khả tích với $\int_a^b f=I$ khi và chỉ khi với mỗi $\varepsilon>0$ có một số $\delta>0$ sao cho
>
> $$|S(f,P,t)-I|<\varepsilon$$
>
> với mọi phân hoạch $P$ có độ mịn nhỏ hơn $\delta$ và mọi cách chọn các điểm $t_k$.

Cách đọc các ký hiệu: $t_k$ là chỗ Oliver ngồi trong dải thứ $k$. Độ mịn là số lớn nhất trong các bề rộng $x_k-x_{k-1}$. $\varepsilon$ là độ chênh cho trước, $\delta$ là độ mịn để trả lời.

Câu chuyện đã đi từ tích phân đến các tổng. Đường về thì ngắn. Nếu chỗ ngồi nào cũng cho gần như cùng một số, ta có thể ngồi gần chỗ sâu nhất của mỗi dải, rồi ngồi gần chỗ nông nhất. Vậy vải và ván đều gần số ấy, và cuộc cược thắng.

Cả hai chữ "mọi" đều cần. Nếu chỉ xét các dải bằng nhau và luôn ngồi ở đầu phải thì các tổng vẫn có thể có giới hạn mà $f$ không khả tích. Câu chuyện sau có một hàm số như thế.

**Những tổng có giới hạn là tích phân.** Chia $[0;1]$ thành các dải bằng nhau và ngồi ở đầu phải thì tổng là $\frac1n\sum f\left(\frac kn\right)$. Vậy

$$\frac{1^2+2^2+\dots+n^2}{n^3}\to\int_0^1x^2\,dx=\frac13,$$

$$\frac1{n+1}+\frac1{n+2}+\dots+\frac1{2n}\to\int_0^1\frac{dx}{1+x}.$$

Giới hạn của tổng thứ hai là diện tích ở dưới mép $\frac1{1+x}$ từ $0$ đến $1$. Đó là lôgarit tự nhiên của $2$, khoảng $0{,}6931$, điều này ở đây ta không chứng minh. Tổng ấy vào khoảng $0{,}6688$ khi $n=10$ và $0{,}6929$ khi $n=1000$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổng Riemann | Oliver trên cái đệm, mỗi dải một lần | Đo mà không phải tìm chỗ sâu nhất |
| Tổng ấy nằm giữa ván và vải | Hai người trong một căn phòng | Chặn sai số |
| Độ mịn | Một nghìn cọc và một dải rộng | Hỏi dải rộng nhất, đừng hỏi số cọc |
| Hàng cọc tốt trước, hàng cọc mịn sau | Cọc dài đứng trong những dải ngắn | Cách chọn nào cũng đi tới tích phân |
| Mọi cách chọn, không phải một cách | Cậu chẳng được gì, cô được tất cả | Đừng tin một chỗ ngồi |

## Thử nghĩ xem

1. Hàm số $x^2$ trên $[0;2]$ được cắt ở $\frac12$ và ở $1$. Lấy điểm giữa của mỗi đoạn. Tổng Riemann bằng bao nhiêu?
2. Các cọc cắm ở $0$; $0{,}1$; $0{,}5$; $0{,}6$ và $1$. Độ mịn là bao nhiêu? Thêm hai cọc nào thì độ mịn xuống còn $0{,}2$?
3. Với cánh đồng có chiều sâu tăng, sai số nhiều nhất là $100$ lần độ mịn. Độ mịn nào chắc chắn đủ nhỏ để sai số dưới $5$ mét vuông?

::: {.answers}
**Lời giải.** 1. $\frac12\cdot\left(\frac14\right)^2+\frac12\cdot\left(\frac34\right)^2+1\cdot\left(\frac32\right)^2=\frac{41}{16}=2{,}5625$. 2. Độ mịn là $0{,}4$. Cọc ở $0{,}3$ và ở $0{,}8$ chia đôi hai đoạn rộng. 3. Mọi độ mịn dưới $0{,}05$, nghĩa là các dải hẹp hơn năm xentimét.
:::

## Ghi chú lịch sử

**Ba mươi tháng cho một điều kiện.** Bernhard Riemann muốn trở thành giảng viên ở Göttingen, và muốn thế ông phải viết luận án thứ hai. Ông viết trong ba mươi tháng. Luận án hỏi những hàm số nào ghép được từ các sóng sin và cosin. Để trả lời, ông phải nói rõ khi nào một hàm số có tích phân, và ông đã đưa ra điều kiện cho việc ấy. Trong buổi giảng cũng bắt buộc phải có, ngày 10 tháng 6 năm 1854, ông nói về nền tảng của hình học. Tên gọi "tích phân Riemann" được tìm thấy trên sách in năm 1907, trong một cuốn của Ernest William Hobson, còn "tổng Riemann" thì năm 1935, trong một cuốn của Joseph Leonard Walsh.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Georg Friedrich Bernhard Riemann", và J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (R)", MacTutor History of Mathematics.*
