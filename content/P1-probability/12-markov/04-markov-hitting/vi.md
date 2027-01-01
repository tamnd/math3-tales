---
title: Bao lâu thì tới vườn?
form: 2
quote: "Trung bình khách đến lúc bảy giờ. Vậy một nửa ông ấy đến lúc sáu giờ, nửa kia đến lúc tám giờ."
by: "Người đầu bếp, lúc dọn bàn"
---

Cô giáo không ngồi xuống. Cô đã đếm đủ 112 bậc và muốn về đến nhà trước tiếng cồng. "Tôi cần một số ngày. Từ ngày mai, bảy giờ sáng nào chúng tôi cũng đến. Buổi sáng đầu tiên có dấu chân trong khu vườn, cả lớp sẽ ăn sáng cạnh nó. Tôi phải báo với thợ làm bánh là bao nhiêu buổi sáng đây?" cô hỏi bà Murloda.

Lúc ấy là tối thứ Năm. Sáng hôm đó dấu chân ở gác diều.

![Hình 1. Con cọp đang ở gác diều. Mấy đêm nữa thì nó ở khu vườn?](figs/01-vi.svg)

Oliver thưa rằng chuyện đó không ai biết được. Có thể ngay ngày mai, mà cũng có thể mất ba tuần.

"Thợ làm bánh không nướng bánh cho những người trả lời như thế," cô giáo đáp.

Chỉ có thể cho cô một số trung bình, như ở Chương 4. Nếu có rất nhiều cô giáo cùng đợi, mỗi cô bắt đầu từ một buổi tối như tối nay, thì trung bình một cô phải đến bao nhiêu buổi sáng? Bạn thử đoán xem. Từ gác diều con cọp sang khu vườn với xác suất $\frac13$, và ở mọi nơi khác trên vòng cũng đúng $\frac13$ như thế.

## Mọi cuộc chờ, từng cuộc một

Oliver làm từ đầu. Xác suất chỉ phải đợi một đêm là $\frac13$. Phải đợi hai đêm nếu đêm đầu nó sang nơi khác và đêm sau mới vào vườn, tức là $\frac23\cdot\frac13$. Đợi đúng ba đêm nghĩa là hai đêm đầu đều trượt:

| Số đêm cho tới khu vườn | 1 | 2 | 3 | 4 |
|---|:---:|:---:|:---:|:---:|
| xác suất | 1/3 | 2/9 | 4/27 | 8/81 |
| số đêm nhân xác suất | 1/3 | 4/9 | 4/9 | 32/81 |

Cứ thế tiếp mãi. Muốn có số trung bình thì phải cộng hàng cuối, mà hàng ấy không có chỗ kết thúc. Oliver đã viết kín một mặt giấy và đang tìm tờ thứ hai. Chương 5 có mẹo tính những tổng như thế. Nhưng Alice đã dừng lại ngay ở cột đầu.

"Cứ để một đêm trôi qua đã, chỉ một đêm thôi," cô nói. Và lúc đó ta đang ở đâu?

## Chỉ nhìn bước đầu tiên

Với xác suất $\frac13$, con cọp đã ở khu vườn, thế là xong. Với xác suất $\frac23$, nó ở một nơi khác trên vòng. Khi ấy cô giáo đã đến một lần mà không được gì, và cô đứng đó y như lúc ban đầu. Con cọp đi tiếp từ chỗ nó đang đứng, mà từ nơi nào trên vòng thì xác suất sang khu vườn cũng vẫn là $\frac13$. Kể từ buổi sáng ấy, trung bình cô còn phải đợi lâu đúng bằng lúc mới bắt đầu.

Gọi thời gian chờ trung bình ấy là $k$. Đằng nào thì một đêm cũng trôi qua. Rồi với xác suất $\frac23$ lại phải cộng thêm đúng $k$ ấy nữa:

$$k=1+\tfrac23\,k$$

"Thế đâu phải câu trả lời. Cậu nói $k$ là gì, mà lại nói bằng chính $k$," Oliver bảo.

![Hình 2. Sau một đêm thì hoặc đã đợi xong, hoặc còn phải đợi lâu y như trước.](figs/02-vi.svg)

Nhưng đây là một phương trình, và ta được phép giải nó. Vế phải có hai phần ba $k$. Bớt đi chừng ấy ở cả hai vế thì còn lại một phần ba $k$, bằng $1$. Vậy $k=3$.

Ba đêm! Còn một kẽ hở phải bịt. Nếu số trung bình là vô hạn thì không được phép bớt đi hai phần ba của nó như thế. Ta hãy đếm các đêm theo cách khác: mỗi đêm tính theo xác suất phải đợi đến đêm ấy. Đêm thứ nhất thì đằng nào cũng phải đợi, đêm thứ hai với xác suất $\frac23$, đêm thứ ba với xác suất $\frac23\cdot\frac23$. Số trung bình là $1+\frac23+\frac49+\frac8{27}+\dots$ Tổng này còn thiếu bao nhiêu thì đến $3$? Sau một số hạng thiếu $2$, sau hai số hạng thiếu $\frac43$, sau ba số hạng thiếu $\frac89$, lần nào cũng bằng hai phần ba chỗ thiếu trước đó. Tổng không bao giờ vượt quá $3$, nên số trung bình không vô hạn.

Bà Murloda thì thích hỏi cuốn sổ hơn. Trong sổ có 730 buổi sáng mà dấu chân ở ngoài khu vườn và về sau lại có dấu chân trong vườn. Với mỗi buổi, họ đếm số đêm cho đến khu vườn kế tiếp. Trung bình là $2{,}99$ đêm. Lần đợi lâu nhất là 19 đêm.

![Hình 3. Xác suất của từng thời gian chờ. Thanh cao nhất ở 1 đêm. Đường đứt nét chỉ số trung bình, 3 đêm.](figs/03-vi.svg)

"Thế từ bữa sáng này đến bữa sáng sau thì mất bao lâu?" cô giáo hỏi, vì cô nghĩ đến các lớp khác. Từ khu vườn thì bước đầu tiên khác đi. Một đêm trôi qua. Với xác suất $\frac12$, con cọp vẫn ở khu vườn. Với xác suất $\frac12$, nó ở trên vòng, và từ đó trung bình phải thêm ba đêm nữa:

$$1+\tfrac12\cdot0+\tfrac12\cdot3=\tfrac52$$

Hai đêm rưỡi. Trong cuốn sổ là $2{,}55$.

Cô giáo ghi "ba", rồi đặt bánh mì cho ba buổi sáng.

## Bao nhiêu miếng bánh?

Thứ Sáu, dấu chân ở quán trà. Mười chín đứa trẻ nhìn khu vườn trống rồi đi học. Nhưng dưới chân cầu thang có 36 học sinh của hai lớp lớn hơn đang đợi, và Oliver có bàn cờ của mình. Đó là bàn cờ thứ nhất, không có mũi tên dành cho các em nhỏ. Mỗi bạn được chơi một ván, từ cổng cho đến hết, và ai tới được chỗ cái bánh thì được một miếng bánh. Cần bao nhiêu miếng?

Bạn còn nhớ luật chơi. Từ cổng, đồng xu đưa lên cầu thang hoặc xuống ao. Trên cầu thang, xúc xắc bảo quay lại cổng, đứng yên, hoặc tới bánh, mỗi khả năng có xác suất $\frac13$. Từ ao thì lên thuyền. Ở trên thuyền, tung đồng xu xong thì hoặc ngã xuống ao, hoặc ngồi yên.

Lần này họ không hỏi về thời gian. Họ hỏi về xác suất: khả năng một người có lúc nào đó tới được chỗ cái bánh là bao nhiêu? Alice đặt cho mỗi ô một chữ, chỉ xác suất khi đi từ ô đó: $g$ từ cổng, $s$ từ cầu thang, $w$ từ ao và $b$ từ thuyền. Rồi cô lại chỉ để một bước trôi qua.

| Ô | Sau một bước | Phương trình |
|---|---|---|
| cổng | cầu thang hoặc ao | $g=\frac12s+\frac12w$ |
| cầu thang | cổng, cầu thang hoặc bánh | $s=\frac13g+\frac13s+\frac13$ |
| ao | thuyền | $w=b$ |
| thuyền | ao hoặc thuyền | $b=\frac12w+\frac12b$ |

Số hạng cuối ở dòng thứ hai là $\frac13\cdot1$, vì người đang ở chỗ cái bánh thì chắc chắn đã tới nơi.

"Từ dưới ao thì chẳng ai tới được cái bánh," Oliver nói, và chuyện này thì cậu biết rõ hơn ai hết. Thế nên $w=0$ và $b=0$, và dòng thứ nhất cho $g=\frac12s$. Thay vào dòng thứ hai: một phần ba $g$ là $\frac16s$, nên

$$s=\tfrac16s+\tfrac13s+\tfrac13=\tfrac12s+\tfrac13.$$

Bớt nửa $s$ ở cả hai vế thì nửa còn lại bằng $\frac13$. Suy ra $s=\frac23$ và $g=\frac13$.

Một bạn ở cổng tới được cái bánh với xác suất $\frac13$. Với 36 bạn thì trung bình là 12 miếng. Oliver cắt bánh thành 14 miếng cho chắc.

![Hình 4. Xác suất tới được cái bánh, ghi trên từng ô.](figs/04-vi.svg)

## Nghiệm thứ hai, rồi thứ ba

Chính một bạn lớp lớn tìm ra chỗ rắc rối. Bạn ấy chỉ nhìn các phương trình mà không nhìn bàn cờ. "Với mấy ô nước thì đặt số nào cũng được. $w$ bằng $b$, phương trình chỉ đòi có thế," bạn ấy nói, rồi lấy số $1$ cho cả hai.

Mà bạn ấy nói đúng. Đây là ba nghiệm, và nghiệm nào cũng thỏa mãn cả bốn phương trình:

| Nếu $w$ và $b$ bằng | cầu thang | cổng | số miếng cho 36 bạn |
|---|:---:|:---:|:---:|
| 0 | 2/3 | 1/3 | 12 |
| 1/2 | 5/6 | 2/3 | 24 |
| 1 | 1 | 1 | 36 |

Theo dòng cuối thì ai cũng được bánh, kể cả người ở dưới đáy ao.

Các phương trình chỉ nói số của những ô kề nhau khớp với nhau thế nào. Chúng không để ý rằng có người cứ quanh quẩn mãi trong nước. Ta phải biết nên lấy nghiệm nào. Đó là dòng đầu, nghiệm nhỏ nhất: nếu không cho phép số âm, thì ở ô nào số của nó cũng không lớn hơn số của các nghiệm khác ở cùng ô ấy.

Muốn thấy vì sao, hãy hỏi xác suất tới được cái bánh sau nhiều nhất $0$, $1$, $2$ bước. Với $0$ bước thì cả bốn ô đều là $0$. Từ đó trở đi, vế phải của các phương trình cho mỗi cột từ cột ngay trước nó. Chẳng hạn với 2 bước, cầu thang được $\frac13\cdot0+\frac13\cdot\frac13+\frac13=\frac49$.

| Nhiều nhất chừng này bước | 0 | 1 | 2 | 3 | đi mãi |
|---|:---:|:---:|:---:|:---:|:---:|
| cổng | 0 | 0 | 1/6 | 2/9 | 1/3 |
| cầu thang | 0 | 1/3 | 4/9 | 29/54 | 2/3 |
| ao, thuyền | 0 | 0 | 0 | 0 | 0 |

Bây giờ hãy đặt một nghiệm bất kỳ bên cạnh, chẳng hạn nghiệm toàn số $1$. Cột $0$ bước không vượt quá nghiệm ấy. Cột sau được tính bằng cùng những tổng kia, nhưng thay số nhỏ hơn vào, mà thay số nhỏ hơn thì không thể ra số lớn hơn. Cột sau vì thế cũng không vượt quá nghiệm ấy, rồi mọi cột tiếp theo cũng vậy. Các cột tăng dần tới xác suất có lúc nào đó tới được cái bánh, nên xác suất này cũng không vượt quá. Nó khớp với các phương trình, vì một bước rồi thêm bao nhiêu bước tùy ý thì vẫn là bao nhiêu bước tùy ý. Nó là một nghiệm, và không nghiệm nào nhỏ hơn nó.

Đến trưa có mười một bạn được bánh, còn 25 bạn ướt chân, ít ra là trên giấy. Oliver ăn nốt ba miếng còn lại.

::: {.verse}
**Bước đầu tiên**

| Cộng bao đêm đợi, cộng hoài,
| giấy đầy hai mặt, tổng dài chưa xong.
| Để qua một tối, ra trông:
| cọp về thì nghỉ, vẫn không thì chờ.
|
| Chờ thêm như buổi ban sơ,
| đêm qua cộng một, bây giờ lại trông.
:::

## Con đường đã đi

![Hình 5. Hàng trên là đường tới một thời gian trung bình. Hàng dưới là đường tới một xác suất.](figs/05-vi.svg)

Thứ Bảy, dấu chân ở bến phà. Bác đánh xe đã để bốn chiếc ghế băng lại trong khu vườn, vì bác thấy chẳng việc gì ngày nào cũng phải chở về. Trời có mưa một chút, đất tốt, và mấy chiếc ghế bắt đầu mọc. Một chiếc đã có hai cái lá.

Sáng Chủ nhật, lần thử thứ ba, màn sương rẽ ra một lát, và bà Murloda vẫy cả hai tay. Dấu chân ở trong khu vườn, giữa chiếc ghế thứ hai và chiếc thứ ba. Bọn trẻ đứng thành vòng quanh nó và nói khe khẽ. Nó to bằng cái đĩa.

"Ba, đúng y như em bảo. Cô không ngờ toán học lại chính xác đến thế," cô giáo nói với Alice.

![Hình 6. Sáng Chủ nhật trong khu vườn.](figs/06-vi.svg)

Alice đỏ mặt và giải thích rằng cả lớp chỉ gặp may. Xác suất để mất đúng ba đêm là $\frac4{27}$, khoảng $0{,}15$, còn xác suất để mười đêm rồi vẫn phải đợi là $\left(\frac23\right)^{10}\approx0{,}017$. Số trung bình không phải là một lời hứa. Cô giáo hiền hậu nghe Alice nói hết, rồi hỏi con số cho tuần sau.

::: {.verse}
**Ghế băng mọc lá**

| Hôm đầu ôm bánh ra vườn,
| cỏ non chưa dấu, hơi sương còn đầy.
| Hôm sau ghế cũng nên cây,
| hai mầm lá nhỏ đã lay trước nhà.
|
| Hôm sau nữa, cọp vừa qua:
| dấu in cạnh ghế, cả ta cùng ngồi.
:::

Tối Chủ nhật, khi đèn đường đã thắp, một con bướm đêm bay dọc con phố dưới chân tháp. Nó bay từ ngọn đèn này sang ngọn đèn kế bên, rồi quay lại, rồi lại bay tiếp. Cô bé nắm tay anh trai và muốn biết nó có trở lại ngọn đèn của hai anh em không.

Trên bàn cờ thì cuối cùng ai cũng đến một chỗ nào đó. Nhưng con phố này chạy ra khỏi thành phố, dọc theo sông rồi đi mãi, và ở đây chưa ai nhìn thấy ngọn đèn cuối cùng của nó. Nếu một con phố không có điểm cuối thì sao?

## Bí mật toán học

> Cho $A$ là một tập hợp các nơi. Khi xuất phát từ $i$, gọi $h_i$ là xác suất để xích có lúc tới được $A$, và $k_i$ là số bước trung bình cho đến khi tới đó.
>
> **Bước đầu tiên cho xác suất:** $h_i=1$ với $i$ thuộc $A$, còn với mọi nơi khác
>
> $$h_i=\sum_jP(i,j)\,h_j.$$
>
> Các số $h_i$ là nghiệm không âm nhỏ nhất: không $h_i$ nào lớn hơn số ứng với $i$ trong một nghiệm không âm khác.
>
> **Bước đầu tiên cho thời gian:** $k_i=0$ với $i$ thuộc $A$, còn với mọi nơi khác
>
> $$k_i=1+\sum_jP(i,j)\,k_j.$$
>
> Ở đây nghiệm đúng cũng là nghiệm không âm nhỏ nhất. Giá trị $\infty$ cũng được phép.

Cách đọc các ký hiệu: chữ nhỏ $i$ trong $h_i$ và $k_i$ là nơi xuất phát. $\sum_j$ cộng qua mọi nơi $j$ mà bước đầu tiên có thể dẫn tới. Trong truyện, $A$ là khu vườn khi hỏi về thời gian, và là cái bánh khi hỏi về xác suất. Lúc xích tới $A$ lần đầu gọi là **thời điểm chạm**.

Thời gian $k_i$ là vô hạn nếu xích có thể không bao giờ tới $A$, vì khi ấy người ta đợi mãi mãi với một xác suất khác $0$. Từ cổng trên bàn cờ của Oliver, thời gian trung bình để tới cái bánh là vô hạn theo nghĩa này. Vì sao lại lấy nghiệm "nhỏ nhất", truyện đã giải thích cho xác suất. Với thời gian thì cũng làm như vậy, cuốn giáo trình có phần này trong bài tập.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bước đầu tiên | Cứ để một đêm trôi qua | Biến một tổng vô tận thành một phương trình |
| Ẩn số có ở cả hai vế | "Còn phải đợi lâu y như trước" | Tính thời gian trung bình |
| Mỗi nơi một chữ | Bàn cờ của Oliver với $g$, $s$, $w$, $b$ | Tính xác suất tới được một nơi |
| Nghiệm nhỏ nhất | Bánh cho người dưới đáy ao | Chọn trong nhiều nghiệm |
| Thời gian trở lại | Từ bữa sáng này đến bữa sáng sau, 5/2 đêm | Sẽ gặp lại ở truyện 12.6 |

## Thử nghĩ xem

1. Bạn tung một đồng xu cân đối cho đến khi được mặt ngửa lần đầu. Trung bình cần bao nhiêu lần tung? Chỉ dùng lần tung đầu tiên.
2. Bây giờ bạn tung cho đến khi được hai mặt ngửa liền nhau. Gọi $a$ là số lần tung trung bình tính từ đầu, và $b$ là số lần trung bình nếu lần tung vừa rồi là ngửa. Hãy viết hai phương trình rồi giải.
3. Vì sao cách lập luận cho cuộc chờ ở gác diều cũng đúng ở bến phà, tuy bến phà có những nơi kề bên khác?

::: {.answers}
**Lời giải.** 1. Một lần tung trôi qua, rồi với xác suất $\frac12$ mọi thứ lại bắt đầu từ đầu: $k=1+\frac12k$, nên $k=2$. 2. Từ đầu, mặt ngửa đưa sang trường hợp thứ hai, mặt sấp đưa về lúc đầu: $a=1+\frac12b+\frac12a$. Ở trường hợp thứ hai, mặt ngửa kết thúc cuộc chơi, mặt sấp đưa về lúc đầu: $b=1+\frac12a$. Phương trình thứ nhất cho $a=2+b$. Vậy $b=1+1+\frac12b$, suy ra $b=4$ và $a=6$. 3. Vì chỉ có một điều đáng kể: đêm nào con cọp cũng vào khu vườn với xác suất $\frac13$, còn không thì nó ở một nơi khác trên vòng, mà từ đó cũng lại là $\frac13$. Nơi ấy là nơi nào thì thời gian chờ cũng không đổi.
:::

## Ghi chú lịch sử

**Công trình in đầu tiên.** Năm 1655, ở Paris, nhà khoa học Hà Lan Christiaan Huygens nghe kể về những bức thư mà Pascal và Fermat đã trao đổi về các trò chơi may rủi. Về lại Hà Lan, ông viết một cuốn sách nhỏ về đề tài này, "De Ratiociniis in Ludo Aleae", trước nó chưa có gì về xác suất được in ra. Ông cũng giải một bài toán về hai người chơi ăn thẻ của nhau cho đến khi một người hết sạch. Ngày nay nó có tên là "bài toán người chơi phá sản".

*Nguồn: MacTutor, "Christiaan Huygens". E. Shoesmith, "Huygens' solution to the gambler's ruin problem", Historia Mathematica 13 (1986).*

**Trò cờ của các nhà toán học.** Năm 1993, ba nhà toán học đăng trên tạp chí The Mathematical Gazette một bài báo có nhan đề "How long is a game of snakes and ladders?", nghĩa là một ván cờ rắn và thang kéo dài bao lâu. Trò chơi ấy cũng là một xích Markov. Ô tiếp theo chỉ phụ thuộc vào ô đang đứng và con xúc xắc. Ô cuối cùng là trạng thái hấp thụ.

*Nguồn: S. C. Althoen, L. King và K. Schilling, The Mathematical Gazette 77 (1993), 71-76.*
