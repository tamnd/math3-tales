---
title: Ném nắm thóc
form: 2
quote: "Tôi đếm đủ cả rồi, đếm tận hai lần. Hạt nào cũng ngon."
by: "Một cô gà mái của kho tuyết, khi được hỏi về cái hồ"
---

Tờ giấy trên bàn bếp rộng bốn kilômét và cao ba kilômét. Ít ra thì mép giấy ghi như thế, và trong bếp của kho tuyết chẳng ai muốn cãi nhau với một tấm bản đồ. Trên đó có một cái hồ, xung quanh là đất, tất cả là $12$ kilômét vuông. Trong đó bao nhiêu là nước? Bờ hồ muốn lượn sao thì lượn, phía tây thụt vào, còn phía đông thì thò ra thành một cái mũi dài.

Muốn cắt thì phải biết dao vào ở đâu và ra ở đâu, mà bờ hồ này chẳng nói cho ai biết. Nhưng có một việc rất dễ: chỉ vào một chỗ bất kỳ thì ai cũng thấy chỗ ấy là nước hay đất. Cô bé Alice thọc tay vào bao thóc của đàn gà, bốc một nắm rồi tung lên cao, để hạt rơi đều khắp tờ giấy. Có đúng $100$ hạt nằm trên bản đồ, trong đó $40$ hạt nằm trên mặt hồ.

"Vậy cứ một trăm phần bản đồ thì bốn mươi phần là nước," cô nói. "$0{,}4\cdot12=4{,}8$ kilômét vuông."

![Hình 1. Tấm bản đồ với 100 hạt thóc. Chấm đặc nằm trên hồ, vòng rỗng nằm trên đất. (Ở trang này, máy tính đã ném thóc thay chúng ta.)](figs/01-vi.svg)

Đây là cả một phương pháp, mang tên một thành phố có sòng bạc nổi tiếng: **phương pháp Monte Carlo**. Khi mọi chỗ trên sàn $Q$ đều có khả năng như nhau, xác suất để một hạt rơi trúng hồ đúng bằng phần của hồ trong cả cái sàn. Vậy trong nhiều hạt, tỉ lệ hạt trúng hồ gần bằng tỉ lệ diện tích. Với tuyết cũng làm được. Khi ấy hạt thóc không nói "nước" hay "đất", mà nói tuyết ở chỗ của mình cao bao nhiêu. Trung bình các chiều cao ấy gần bằng chiều cao trung bình, và thể tích bằng diện tích sàn nhân chiều cao trung bình:

$$\int_Qf\approx v(Q)\cdot\frac{f(\mathbf x_1)+f(\mathbf x_2)+\dots+f(\mathbf x_N)}N$$

Với cái hồ, $f$ bằng $1$ trên mặt nước và bằng $0$ trên đất. Chẳng ai cần công thức của bờ hồ, mà cũng chẳng ai phải tính tích phân nào.

## Đàn gà

Ông bán sữa chưa kịp tự tay đếm lại thì cửa bếp đã bị bỏ ngỏ hơi lâu.

::: {.verse}
**Đàn gà và cái hồ**

| Trăm hạt thóc trên giấy,
| Hạt ướt với hạt khô.
| Mấy chị gà qua đấy
| Ngó xuống một cái hồ.
|
| Chẳng hỏi hồ mấy thước,
| Chẳng ghi chép làm chi.
| Bốn mươi hạt dưới nước
| Vào diều cả, rồi đi.
:::

Thế là Alice phải ném lại, và lần này chỉ có $38$ hạt nằm trên hồ. Kết quả là $4{,}56$ kilômét vuông. Cái hồ thì có thay đổi gì đâu. Ông bán sữa lại đau bụng, vì đây lại là một chuyện "khoảng chừng", mà lần này còn chẳng ai nói được "khoảng chừng" là chừng nào. Cô bốc thêm thóc.

| Số hạt | 100 | 100 | 400 | 1600 | 6400 |
|---|---:|---:|---:|---:|---:|
| Trên hồ | 40 | 38 | 172 | 672 | 2668 |
| Diện tích, kilômét vuông | 4,80 | 4,56 | 5,16 | 5,04 | 5,00 |

(Người đo đất trong thung lũng đã kiên nhẫn đo cái hồ, và ông tìm được $5{,}00$.) Muốn sai số chỉ còn một nửa thì phải ném số hạt gấp mấy lần? Bạn hãy chọn một con số rồi hẵng đọc tiếp.

## Sai số thường gặp

Ta thử hỏi riêng một hạt. Hạt ấy hoặc nói "tất cả là hồ", tức là $12$, hoặc nói "chẳng có hồ nào", tức là $0$. Sự thật là $5$, nên hạt thóc sai $7$ hoặc sai $5$. Trong mười hai hạt thì chừng năm hạt nói $12$, bảy hạt nói $0$. Vậy trung bình của bình phương các sai số là $\frac{5\cdot7^2+7\cdot5^2}{12}=35$. Căn bậc hai của số này, $\sqrt{35}\approx5{,}9$, là sai số thường gặp của một hạt. Ở trường người ta gọi đó là **độ lệch chuẩn**.

Còn hai hạt thì sao? Giả sử hạt thứ nhất thừa $7$. Hạt thứ hai chẳng biết gì về chuyện ấy. Trong mười hai trường hợp, có năm trường hợp hạt này thừa $7$ và bảy trường hợp thiếu $5$, nên tích của hai sai số trung bình là

$$\frac{5\cdot(7\cdot7)+7\cdot(7\cdot(-5))}{12}=0$$

Nếu hạt thứ nhất sai $-5$ thì kết quả cũng thế. Bây giờ ta cộng sai số của $N$ hạt rồi bình phương tổng. Mọi tích của hai sai số khác nhau đều có trung bình bằng $0$. Còn lại $N$ bình phương, mỗi cái chừng $35$. Do đó tổng các sai số chỉ chừng $\sqrt{35N}$, chứ không phải $N$ lần $5{,}9$: chỗ thừa và chỗ thiếu bù bớt cho nhau. Muốn có trung bình, ta chia cho $N$:

$$\text{sai số thường gặp}=\frac{\sqrt{35}}{\sqrt N}\approx0{,}59\ \text{ khi }N=100$$

Ở trường người ta gọi đó là **sai số chuẩn**. Dấu căn trả lời câu hỏi ban nãy. Muốn sai số còn một nửa thì cần số hạt gấp $4$ lần, muốn còn một phần mười thì cần gấp $100$ lần. Đây không phải lời hứa cho từng lần ném. Cứ ba lần ném thì chừng hai lần sai ít hơn số này, và trong $100$ lần thì chừng $95$ lần sai chưa đến hai lần số này. Hai tỉ lệ ấy ta đành tin, còn lý do thuộc về lý thuyết xác suất.

"Nhưng cháu đã dùng số $5$ để tính," ông bán sữa nói, "mà số $5$ chính là thứ ta đang tìm." Ông nói đúng. Ai chỉ có những hạt thóc trong tay thì dùng luôn tỉ lệ của chúng. Nếu tỉ lệ hạt rơi xuống nước là $p$ thì cũng phép tính trên cho một hạt sai số $12\sqrt{p\,(1-p)}$. Lần ném đầu tiên của Alice có $p=0{,}4$, vậy

$$12\cdot\sqrt{\frac{0{,}4\cdot0{,}6}{100}}\approx0{,}59$$

Chỉ riêng những hạt thóc đã nói được: $4{,}8$ kilômét vuông, với sai số thường gặp chừng $0{,}59$.

![Hình 2. Mỗi chấm là kết quả của cả một lần ném, với mỗi số hạt có hai mươi lần ném. Dải màu chỉ sai số thường gặp. Khi số hạt gấp bốn, dải hẹp còn một nửa. Ở cột đầu có chín trong hai mươi chấm nằm ngoài dải: tỉ lệ hai phần ba chỉ đúng khi ném rất nhiều lần.](figs/02-vi.svg)

Oliver cũng đã ném. Cậu giữ tay thật thấp ngay phía trên giữa bản đồ để khỏi mất hạt nào xuống gầm bếp, và cậu được $85$ hạt dưới nước, tức là một cái hồ rộng $10{,}2$ kilômét vuông. Ở đây ném thêm bao nhiêu hạt cũng chẳng ích gì. Nếu có chỗ dễ trúng hơn chỗ khác thì kết quả kể về bàn tay nhiều hơn là về cái hồ.

![Hình 3. Bên trái: lần ném đầu tiên của Alice, đều khắp bản đồ. Bên phải: Oliver ném từ bàn tay giữ thấp phía trên giữa bản đồ. Vẫn cái hồ ấy, nhưng 85 hạt chứ không phải 40.](figs/03-vi.svg)

## Tấm lưới kiên nhẫn

Ông bán sữa không tin thứ gì bay trong không khí. Ông thích lưới hơn, giữa mỗi ô cắm một que đo, như trong Truyện 10.1. Cách nào tốt hơn? Họ thử cả hai ở căn phòng xanh, nơi tuyết cao $e^{x+y}$ đêximét và thể tích đã biết: $295{,}2$ lít. Mọi sai số ở đây tính bằng lít, và máy tính đã cộng giúp bao nhiêu que đo ấy.

| Số que hoặc số hạt | 4 | 16 | 64 | 256 | 1024 |
|---|---:|---:|---:|---:|---:|
| Sai số của lưới | 6,07 | 1,53 | 0,38 | 0,10 | 0,02 |
| Sai số thường gặp khi ném | 61,0 | 30,5 | 15,2 | 7,6 | 3,8 |

Lưới thắng, mà thắng đậm. Khi số điểm gấp bốn lần, sai số của cách ném còn một nửa, còn sai số của lưới chỉ còn một phần tư. Vì sao? Ta nhìn vào một ô. Ngay giữa ô, ta áp một tấm ván phẳng vào mặt tuyết sao cho ván chạm tuyết. Về một phía, ván nhô cao hơn chiều cao đã đo, về phía đối diện thì ván thấp hơn đúng bấy nhiêu. Tính trên cả ô, hai phần ấy bù nhau, nên độ nghiêng chẳng gây ra sai số nào. Chỉ còn lại độ cong, tức là khe hở giữa mặt tuyết và tấm ván. Khe ấy lớn theo bình phương khoảng cách: gần lại một nửa thì khe chỉ còn một phần tư. (Với chiều cao $xy$ ở Truyện 10.1 thì cả khe hở cũng tự bù nhau. Ở hai góc đối nhau của ô, mặt tuyết cao hơn tấm ván, còn ở hai góc kia thì thấp hơn đúng bấy nhiêu. Vì thế ở đó mười sáu que là đủ.)

![Hình 4. Một ô của lưới, nhìn từ bên cạnh. Ở bên phải tấm ván nghiêng thừa bao nhiêu thì ở bên trái thiếu bấy nhiêu. Chỉ còn lại khe hẹp giữa tấm ván và mặt tuyết.](figs/04-vi.svg)

Cũng phải nói thêm: lý do này cần mặt tuyết không có bậc nhảy và không gãy góc. Ở bờ hồ, chiều cao nhảy từ $0$ lên $1$, và sai số đến từ những ô bị bờ hồ cắt ngang. Một tấm lưới $12$ nhân $9$ có $44$ điểm giữa nằm trên hồ, cho kết quả $4{,}89$. Như vậy vẫn tốt. Sai số vẫn không thể quá tổng diện tích các ô bị bờ hồ cắt ngang, và lưới càng mịn thì tổng ấy càng gần $0$. Nhưng không còn ai hứa rằng số điểm gấp bốn lần thì sai số chỉ còn một phần tư.

## Mười hướng

Vậy thì đừng bao giờ ném thóc nữa? Ông bán sữa có mười căn phòng, và chẳng ai biết mùa đông tới tuyết trong mỗi phòng sẽ cao bao nhiêu. Chiều cao nào từ $0$ đến $1$ mét cũng có thể xảy ra. Như thế, một mùa đông là một bộ mười con số, tức là một điểm trên một cái sàn có mười hướng. Với tờ hóa đơn thì các chiều cao được cộng lại, nên chỉ cần mười giá trị trung bình thông thường, mỗi phòng một giá trị. Nhưng ông còn muốn mua một cây thước đo cho căn phòng đầy nhất, và hỏi: trung bình thì tuyết trong phòng đầy nhất cao bao nhiêu? Con số này không phải một tổng. Nó phụ thuộc vào cả mười chiều cao cùng lúc, và trung bình của nó là một tích phân có mười biến.

Cứ để ông thử với tấm lưới của ông, mỗi hướng chỉ hai que thôi. Trên đoạn thẳng là $2$ que, trên hình vuông là $4$, trong hình lập phương là $8$. Với mười hướng là $2^{10}=1024$, với hai mươi hướng là $2^{20}=1\,048\,576$. Mà lưới mỗi hướng hai que thì chẳng ai dám gọi là mịn.

![Hình 5. Mỗi hướng hai que: 2 trên đoạn thẳng, 4 trên hình vuông, 8 trong hình lập phương. Thêm một hướng là số que gấp đôi.](figs/05-vi.svg)

Ngay cả khi mặt tuyết trơn tru, sai số của lưới cũng chỉ tỉ lệ với bình phương của bước lưới. Bước lưới còn một nửa thì sai số còn một phần tư, và khi ấy hướng nào cũng cần số que gấp đôi, cả $n$ hướng thì gấp $2^n$ lần. Muốn sai số còn một nửa, bước lưới phải nhỏ đi $\sqrt2$ lần, vì $\big(\frac1{\sqrt2}\big)^2=\frac12$. Khi ấy mỗi hướng cần số que gấp $\sqrt2$ lần, và $n$ hướng thì gấp $(\sqrt2)^n=2^{n/2}$ lần. Còn trong lý do của cách ném thóc thì số hướng không hề xuất hiện.

| Để sai số còn một nửa | 2 hướng | 4 hướng | 10 hướng | 20 hướng |
|---|---:|---:|---:|---:|
| Lưới, số điểm gấp | 2 | 4 | 32 | 1024 |
| Ném, số điểm gấp | 4 | 4 | 4 | 4 |

![Hình 6. Cái giá để sai số còn một nửa: số điểm phải tăng gấp bấy nhiêu lần. Lúc đầu lưới rẻ hơn, đến bốn hướng thì hai cách ngang giá, rồi từ đó ném rẻ hơn.](figs/06-vi.svg)

Alice nhờ máy tính ném một trăm mùa đông. Trung bình, tuyết trong phòng đầy nhất cao $0{,}91$ mét, với sai số thường gặp $0{,}01$. (Giá trị đúng là $\frac{10}{11}$.) Vậy khi ít hướng và mặt tuyết trơn, không gãy góc, ta dùng lưới. Khi nhiều hướng hoặc bờ quá ngoằn ngoèo, ta ném.

## Con đường đã đi

![Hình 7. Con đường từ một nắm thóc đến cái giá của mười hướng.](figs/07-vi.svg)

Đàn gà đã bị nhốt lại, tiền nước hồ đã trả xong, và kho tuyết chỉ còn đúng một cánh cửa. Đó là cánh cửa cuối hành lang, mở thẳng vào lòng núi. Ông bán sữa hé cửa chừng một gang tay. Bên trong có tuyết, càng xa càng thấp, kéo dài đến hết tầm ánh đèn. Ở đầu kia không có bức tường nào. Chỉ có thể ném thóc cho đều trên một cái sàn có chỗ kết thúc. Nếu sàn không kết thúc ở đâu cả thì tích phân sẽ ra sao?

## Bí mật toán học

> **Lưới các điểm giữa:** chia hình hộp $Q$ thành những ô có đường chéo không quá $d$. Nếu $f$ có các đạo hàm cấp hai liên tục và theo mọi hướng đều cong không quá $M$ thì
>
> $$\Big|\int_Qf-\sum_Rf(\mathbf c_R)\,v(R)\Big|\le\frac{M\,d^2}8\,v(Q)$$
>
> trong đó $\mathbf c_R$ là điểm giữa của ô $R$.
>
> **Phương pháp Monte Carlo:** cho $\mathbf x_1,\dots,\mathbf x_N$ rơi độc lập với nhau và rơi đều trên $Q$. Khi đó
>
> $$\int_Qf\approx\frac{v(Q)}N\sum_{i=1}^Nf(\mathbf x_i)\quad\text{với sai số thường gặp}\quad v(Q)\,\frac\sigma{\sqrt N}$$
>
> trong đó $\sigma$ là độ lệch chuẩn của chiều cao $f$ trên $Q$, tức là lấy $f$ trừ giá trị trung bình của $f$, bình phương, lấy trung bình rồi khai căn.
>
> **Sai số còn một nửa:** với $n$ hướng, lưới cần số điểm gấp chừng $2^{n/2}$ lần, còn ném thì cần gấp $4$ lần.

Cách đọc các ký hiệu: $v(Q)$ là diện tích hoặc thể tích của hình hộp $Q$, với tấm bản đồ thì bằng $12$. Chữ đậm $\mathbf x_i$ là chỗ của hạt thứ $i$ với mọi tọa độ. "Cong không quá $M$" nghĩa là: ta đi trên $Q$ theo một đường thẳng bất kỳ, mỗi đơn vị thời gian đi một đơn vị độ dài, thì đạo hàm cấp hai của chiều cao theo thời gian luôn nằm giữa $-M$ và $M$. (Với chiều cao $x^2$, đạo hàm ấy bằng $2$ khi đi về đông và bằng $0$ khi đi về bắc, nên $M=2$.) Từ giữa ô ra đến mép xa nhất là $\frac d2$, nên khe hở so với tấm ván phẳng không quá $\frac12M(\frac d2)^2=\frac{Md^2}8$. Chữ $\sigma$ đọc là "xích-ma". Trên tấm bản đồ, $f$ chỉ bằng $1$ hoặc $0$, và một hạt nói $12f$. Vậy sai số thường gặp $\sqrt{35}$ của một hạt là $12\,\sigma$, tức là $v(Q)\,\sigma$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phương pháp Monte Carlo | Những hạt thóc trên bản đồ | Tính tích phân khi không có công thức cho cái sàn |
| Sai số thường gặp $\sigma v(Q)/\sqrt N$ | Dải màu hẹp còn một nửa | Nói rõ "khoảng chừng" là chừng nào |
| Rơi cho đều | Bàn tay của Oliver trên bản đồ | Điều kiện duy nhất của mọi lần ném |
| Lưới các điểm giữa | Tấm ván chạm tuyết ở giữa ô | Ít hướng, mặt tuyết trơn, không gãy góc |
| Nhiều hướng | Hai que theo mỗi hướng trong hai mươi hướng | Biết khi nào lưới thành quá đắt |

## Thử nghĩ xem

1. Vì sao dùng số hạt gấp mười mà sai số khi ném không nhỏ đi mười lần?
2. Hãy đo $\iint(x^2+y^2)\,dA$ trên sàn $1$ nhân $1$ bằng một que ở chính giữa, rồi bằng lưới $2$ nhân $2$ que. Giá trị đúng là $\frac23$. Hai sai số so với nhau thế nào?
3. Nếu hồ phủ kín cả tấm bản đồ thì sao? Khi ấy sai số thường gặp của cách ném là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Sai số của từng hạt bù bớt cho nhau, nên tổng của chúng chỉ tăng như $\sqrt N$. Chia cho $N$ thì còn $\frac1{\sqrt N}$. Số hạt gấp mười làm sai số nhỏ đi khoảng $\sqrt{10}\approx3{,}2$ lần. 2. Một que tại $(\frac12;\ \frac12)$ cho $\frac14+\frac14=\frac12$. Bốn que tại các chỗ có tọa độ $\frac14$ và $\frac34$ cho $2\cdot\frac12(\frac1{16}+\frac9{16})=\frac58$. Hai sai số là $\frac23-\frac12=\frac16$ và $\frac23-\frac58=\frac1{24}$, tức là còn một phần tư. 3. Sẽ bằng $0$. Hạt nào cũng nói $12$, và hạt nào cũng đúng. Câu trả lời của các hạt càng ít khác nhau thì phương pháp càng chắc.
:::

## Ghi chú lịch sử

**Ván bài trên giường bệnh.** Năm 1946, nhà toán học Stanislaw Ulam đang dưỡng bệnh và chơi bài một mình cho qua ngày. Ông tự hỏi: trò xếp bài Canfield, chơi với $52$ lá, có bao nhiêu phần trăm cơ hội xếp được trọn vẹn? Ông mất nhiều thời gian tìm cách tính. Rồi ông nghĩ, hay là cứ bày ra chơi một trăm ván rồi đếm, chẳng phải thiết thực hơn sao. Ông kể ý ấy với John von Neumann, và năm 1949 ông cùng Nicholas Metropolis công bố một bài báo nhan đề "Phương pháp Monte Carlo". Một trăm ván bài là một trăm hạt thóc, còn những ván xếp được thì nằm trên mặt hồ.

*Nguồn: R. Eckhardt, "Stan Ulam, John von Neumann, and the Monte Carlo Method", Los Alamos Science, số đặc biệt 1987; MacTutor History of Mathematics, "Stanislaw Ulam".*

**Ném que qua vai.** Georges-Louis Leclerc, bá tước Buffon, nổi tiếng nhờ những công trình về tự nhiên. Ông còn làm một thí nghiệm mà ai đứng sau lưng nhìn hẳn phải thấy lạ. Ông ném những cái que qua vai xuống sàn lát gạch, rồi đếm xem bao nhiêu lần que rơi vắt ngang đường nối giữa hai viên gạch. Năm 1777 ông mô tả thí nghiệm ấy với một cây kim, và người ta bàn cãi về nó rất nhiều. Xác suất này tính được, và trong kết quả có số $\pi$. Vậy ai chịu khó ném thật nhiều rồi đếm thì cái sàn sẽ cho một giá trị của $\pi$, kèm theo sai số thường gặp của một lần ném.

*Nguồn: MacTutor History of Mathematics, "Georges Louis Leclerc Comte de Buffon".*
