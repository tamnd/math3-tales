---
title: Ướt, rách, hoặc cả hai
form: 2
quote: "Trong số một trăm bảy mươi lăm lá thư, có một trăm chín mươi lá bị hỏng."
by: "Bác phân thư ca đêm, báo cáo về trận bão"
---

Bác phân thư ca đêm ở bưu điện quen hết mọi người trong thành phố mà chưa từng gặp một ai. Bác đi làm khi đường đã vắng và về nhà khi đường chưa đông. Nhưng ba mươi năm nay phong bì nào cũng qua tay bác. Bác biết ai viết ấn bút quá mạnh, ai vừa dọn nhà vội vàng, ai còn nợ bà cô một lá thư trả lời từ mùa xuân. Bác nhắc đến họ bằng giọng trìu mến, như người ta nhắc đến các nhân vật trong một cuốn tiểu thuyết.

Rồi đến đêm bão. Biển lách qua khe cửa vào phòng phân thư, gió trèo qua cửa sổ, và cả hai cùng nhau lục hết chồng thư. Bác phân thư cứu được tất cả. Bác đánh số từng lá, phơi trên sợi dây phía trên bếp lò, ghi số của những lá bị ướt vào một danh sách, số của những lá bị rách vào một danh sách khác, rồi gửi hết đi theo chuyến thư sáng. Xong đâu đấy, bác viết báo cáo cho bưu điện trung tâm.

| Thư của đêm hôm ấy | Số lá |
|---|---:|
| Bị ướt | 102 |
| Bị rách | 88 |
| Bị hỏng | 190 |
| Tất cả thư trong phòng | 175 |

Bưu điện trung tâm trả lại bản báo cáo. Bên lề có ai vẽ một dấu hỏi, không to, nhưng rất ngay ngắn.

Lúc Alice và Oliver ghé vào, bác đang nằm trên sàn, tay cầm đèn, soi xuống gầm bếp lò. Đây là hai người đầu tiên của thành phố mà bác được gặp. Bác lịch sự bảo Oliver rằng cứ theo nét chữ thì bác tưởng cậu cao hơn.

"Còn thiếu mười lăm lá," bác giải thích. "Hỏng một trăm chín mươi lá thì ít nhất phải có một trăm chín mươi lá. Bác mới tìm được một trăm bảy mươi lăm. Mấy lá kia chắc chưa đi xa được đâu."

![Hình 1. Phòng phân thư, ba ngày sau trận bão. Sợi dây phơi đã trống, chỉ còn lại các danh sách.](figs/01-vi.svg)

## Một trận bão nhỏ

Hỏi chính những lá thư thì không được nữa, vì giờ này chúng đã nằm trong túi áo người ta ở khắp thành phố. Alice bèn xin mười hai chiếc phong bì cũ và một bình tưới. Mười hai chiếc thì liếc một cái là thấy hết.

Hai bạn đánh số phong bì rồi bày ra sàn. Oliver làm mưa. Chẳng may Euclid đang ngủ trên đống phong bì, và khi mưa bắt đầu rơi thì chú mèo giương hết móng vuốt, phóng thẳng một mạch ra ngoài. Trận bão kết thúc sớm hơn dự định, và hai bạn ngồi đếm. Bảy phong bì bị ướt. Sáu phong bì bị rách. Vị chi mười ba phong bì hỏng trong số mười hai chiếc.

Vẫn chuyện lạ ấy, nhưng lần này đủ bé để nhìn cho kỹ. Trước khi đọc tiếp, bạn thử đoán xem: chiếc phong bì thứ mười ba ở đâu?

Alice lấy dây quây một vòng quanh những phong bì ướt, rồi một vòng nữa quanh những phong bì rách. Chỉ có một cách quây được: hai vòng phải chờm lên nhau.

![Hình 2. Mười hai phong bì sau trận bão nhỏ. Ba chiếc nằm trong cả hai vòng, hai chiếc nằm ngoài cả hai.](figs/02-vi.svg)

Chẳng có chiếc thứ mười ba nào cả. Các phong bì số 5, 6 và 7 vừa ướt vừa rách. Khi đếm phong bì ướt, chúng có mặt. Khi đếm phong bì rách, chúng lại có mặt lần nữa. Tổng $7+6$ đếm ba chiếc ấy hai lần, nên thừa ra $3$.

::: {.verse}
**Chiếc phong bì thứ mười ba**

| Phong bì mười hai chiếc,
| Bảy chiếc ướt vì mưa,
| Sáu chiếc mèo cào rách:
| Mười ba, một chiếc thừa!
|
| Tìm chiếc thừa chẳng thấy,
| Soi gầm ghế, gầm lò,
| Hỏi mèo, mèo chỉ ngáp,
| Chẳng nói nhỏ nói to.
|
| Thì ra có ba chiếc
| Vừa rách vừa ướt đó:
| Gọi "Ướt!", thưa: "Có em!"
| Gọi "Rách!", lại thưa: "Có!"
:::

## Mỗi chiếc một lần

Ta đặt tên ngắn cho hai vòng dây. Tập hợp các phong bì ướt là $A$, tập hợp các phong bì rách là $B$. **Tập hợp** là một nhóm gồm những thứ nào đó, còn $\lvert A\rvert$ là số phần tử, tức là số thứ nằm trong nhóm. Ở đây $\lvert A\rvert=7$ và $\lvert B\rvert=6$.

Những phong bì nằm trong ít nhất một vòng làm thành **hợp** $A\cup B$. Những phong bì nằm trong cả hai vòng làm thành **giao** $A\cap B$. Nói bằng lời, hợp là "ướt hoặc rách", và phải cẩn thận với chữ "hoặc" bé nhỏ này. Có người mời bạn trà hoặc cà phê mà bạn cầm cả hai tách thì người ấy sẽ ngạc nhiên. Trong toán học, bạn cứ việc cầm cả hai: "ướt hoặc rách" luôn tính cả "vừa ướt vừa rách".

Bây giờ thì sửa được con số mười ba:

$$\lvert A\cup B\rvert=\lvert A\rvert+\lvert B\rvert-\lvert A\cap B\rvert=7+6-3=10$$

Vì sao công thức này dùng được cho hai tập hợp bất kỳ, chứ đâu chỉ cho mười hai phong bì đây? Ta đi theo một phong bì qua cả phép tính. Phong bì chỉ ướt được đếm một lần cùng với $A$, rồi thôi. Phong bì chỉ rách được đếm một lần cùng với $B$. Phong bì vừa ướt vừa rách được đếm hai lần và bị bớt một lần, còn lại một. Phong bì lành lặn thì không có mặt ở đâu hết. Rốt cuộc mỗi phong bì hỏng được đếm đúng một lần.

![Hình 3. Bảy phong bì ướt xếp nối với sáu phong bì rách thì chiếm mười ba chỗ, trong đó 5, 6 và 7 có mặt hai lần. Đẩy cho chồng lên nhau thì chỉ còn mười.](figs/03-vi.svg)

Đây là trường hợp nhỏ nhất của **nguyên lý bao hàm và loại trừ**: trước hết ta gom vào quá tay, sau đó loại ra phần đã gom thừa. Sách ở ta hay gọi gọn là **nguyên lý bù trừ**.

Bác phân thư mang hai danh sách thật ra. Bác đọc từng số ở danh sách ướt, Alice dò trong danh sách rách, và cứ mỗi lần dò thấy thì Oliver gạch một gạch. Có tất cả $60$ gạch. Vậy số thư bị hỏng là

$$102+88-60=130$$

và số thư lành lặn là $175-130=45$.

Bác phân thư nhẹ cả người, nhưng bác cũng là người kỹ tính. Nếu $60$ lá bị đếm hai lần, sao lại chỉ thừa có $15$? Ấy là vì bản báo cáo đem $190$ so với tất cả thư trong phòng, mà trong đó có $45$ lá lành lặn. Số $190$ nhiều hơn $130$ lá hỏng tới $60$, nhưng chỉ nhiều hơn $175$ lá thư có $60-45=15$.

Con số $60$ không tính ra được từ $102$ và $88$. Phải có người ngồi so hai danh sách với nhau.

## Cứ bốn ô, cứ sáu ô

Đôi khi có thể biết phần "cả hai" mà không cần danh sách nào, nếu chịu nghĩ xem "cả hai" nghĩa là gì. Trong phòng phân thư có một bức tường $100$ ô đựng thư, đánh số từ $1$ đến $100$. Trận bão qua đây lại ngăn nắp lạ lùng: cứ bốn ô thì có một ô đọng nước, cứ sáu ô thì có một ô bật mất cánh cửa. Bác thợ mộc phải ghé bao nhiêu ô?

Các ô đọng nước mang số chia hết cho $4$, nên có $100/4=25$ ô. Với số $6$, ta chia $100$ cho $6$ rồi bỏ phần dư, vì sau ô $96$ không còn đủ sáu ô nữa. Được $16$ ô. Còn "cả hai" thì Oliver đáp ngay không cần nghĩ: bốn nhân sáu là hai mươi tư, vậy cứ hai mươi tư ô lại có một ô bị cả hai. Đó là các ô $24$, $48$, $72$ và $96$, và bác thợ mộc phải ghé $25+16-4=37$ ô.

Bác phân thư thò tay vào ô số $12$. Trong ô có nước, cửa cũng không còn, mà $12$ đâu có chia hết cho $24$.

Một ô bị cả hai lỗi khi số của ô vừa chia hết cho $4$ vừa chia hết cho $6$. Số đầu tiên như thế không phải là $4\cdot6=24$. Hai số này có chung thừa số $2$, nên chỉ cần một nửa của $24$ là đủ, tức là $12$. Sau $12$, cứ mười hai ô lại gặp một ô, ở giữa thì không có ô nào. Thật vậy, đem một số như thế chia cho $12$ thì ta chỉ bớt đi từng mười hai một, mà $12$ cũng chia hết cho $4$ và cho $6$. Vậy phần dư vẫn chia hết cho cả hai. Phần dư lại nhỏ hơn $12$, nên chỉ có thể là $0$. Từ $1$ đến $100$ có $8$ số chia hết cho $12$:

$$25+16-8=33$$

Bác thợ mộc ghé $33$ ô, còn $67$ ô vẫn tốt.

![Hình 4. Bức tường ô đựng thư. Cứ bốn ô có một ô đọng nước, cứ sáu ô có một ô mất cửa. Tám ô bị cả hai lỗi là các bội của 12.](figs/04-vi.svg)

## Danh sách thứ ba

Bản báo cáo thứ hai gửi đi, rồi cũng quay về. Bưu điện trung tâm muốn biết những dấu chân mèo là thế nào.

Chuyện ấy thì trong phòng ai cũng rõ. Đêm bão, Euclid không ưa cái sàn ướt, nên đã giẫm lên thư mà đi qua phòng. Bác phân thư cũng có danh sách những lá in dấu chân, tất cả $50$ lá, chỉ là bác ngại không muốn nhắc. Bây giờ có ba tập hợp: $A$ là thư ướt, $B$ là thư rách, $C$ là thư có dấu chân. Cả ba ngồi so từng cặp danh sách.

| Có trong cả hai danh sách | Số lá |
|---|---:|
| Ướt và rách | 60 |
| Ướt và có dấu chân | 32 |
| Rách và có dấu chân | 28 |
| Cộng lại | 120 |

Đến lúc này thì Oliver đã thạo. Cộng các danh sách lại, rồi bớt phần nằm trong hai danh sách: $102+88+50=240$, và $240-120=120$. Cậu viết số $120$ rồi gạch chân.

Alice nhìn dòng ấy một lúc. Ướt hoặc rách đã là $130$ lá, vậy mà ở đây chỉ còn $120$. Một con mèo đi qua đống thư, thế là mười lá bỗng lành trở lại.

Dĩ nhiên là vô lý. Thêm một kiểu hỏng thì số thư hỏng có thể tăng, có thể giữ nguyên, chứ không thể giảm. Đành quay về với mười hai phong bì. Chân Euclid vẫn còn ướt, và chú mèo vui lòng đi qua thêm một lượt. Chú giẫm lên các số 4, 7, 10 và 11. Bây giờ $7+6+4=17$, còn các cặp vòng dây có chung $3$, $2$ và $2$ phong bì, cộng lại là $7$. Thế thì $17-7=10$, vậy mà có tới $11$ phong bì nằm trong vòng dây. Chiếc nào đã bị bỏ quên?

![Hình 5. Ba vòng dây. Chỉ còn phong bì số 12 là lành lặn.](figs/05-vi.svg)

Đó là số 7, nằm ngay chính giữa. Chiếc này đã ướt, đã rách, lại bị giẫm lên, nên được đếm ba lần. Nhưng số 7 cũng thuộc về cả ba cặp, nên bị bớt ba lần. Chiếc phong bì hỏng nặng nhất phòng lại vắng mặt trong số những chiếc bị hỏng. Phải trả lại chiếc ấy, một lần.

| Phong bì có | Được đếm trong danh sách | Bị bớt trong các cặp | Được trả lại | Cuối cùng |
|---|---:|---:|---:|---:|
| Một lỗi | 1 | 0 | 0 | 1 |
| Hai lỗi | 2 | 1 | 0 | 1 |
| Ba lỗi | 3 | 3 | 1 | 1 |

![Hình 6. Ba phong bì đi qua phép tính. Dấu đặc là một lần đếm, dấu rỗng là một lần bớt.](figs/06-vi.svg)

Kiểu phong bì hỏng nào cũng có một hàng trong bảng, nên bảng này chứng minh quy tắc cho ba tập hợp bất kỳ, dù to hay nhỏ. Tập hợp những thứ nằm trong cả ba là $A\cap B\cap C$:

$$\begin{aligned}\lvert A\cup B\cup C\rvert={}&\lvert A\rvert+\lvert B\rvert+\lvert C\rvert\\&-\lvert A\cap B\rvert-\lvert A\cap C\rvert-\lvert B\cap C\rvert\\&+\lvert A\cap B\cap C\rvert\end{aligned}$$

Với mười hai phong bì, ta được $17-7+1=11$, đúng như phải thế. Với thư thật, họ dò cùng lúc cả ba danh sách và thấy $20$ lá có tên ở khắp nơi. Vậy $240-120+20=140$ lá bị hỏng, và $175-140=35$ lá lành lặn.

Alice muốn nhìn tận mắt. Cô vẽ ba vòng tròn rồi điền số từ trong ra ngoài. Chính giữa là $20$. Vừa ướt vừa rách có $60$ lá, trong đó $20$ lá đã nằm ở giữa, vậy $40$ lá ở ngay bên cạnh. Khi các phần chung đã yên chỗ, vòng ướt còn cần $102-40-20-12=30$, và hai vòng kia cũng điền như vậy.

![Hình 7. 175 lá thư. Mỗi lá nằm trong đúng một phần, và bảy phần bên trong các vòng tròn cộng lại được 140.](figs/07-vi.svg)

Bác phân thư viết bản báo cáo thứ ba. Lần này bác kể những lá lành lặn trước. Rồi theo thói quen, bác soi xuống gầm bếp lò thêm một lần nữa, và tìm thấy Euclid.

## Con đường đã đi

![Hình 8. Từ hai danh sách đến ba. Phần nào đếm thừa thì bớt đi, phần nào bớt thừa thì trả lại.](figs/08-vi.svg)

Ấm nước trên bếp lò cũng có đôi lời về chuyện này. Ấm lấy hơi thật dài rồi hát:

::: {.verse}
**Bài hát của ấm nước**

| Cộng ba danh sách vào nhau,
| Số thành lớn quá, bớt mau phần thừa.
| Từng đôi danh sách, nhớ chưa,
| Chung bao nhiêu lá, bớt vừa bấy nhiêu.
| Lá ba lỗi thiệt thòi nhiều:
| Ba lần cộng, lại trừ liều cả ba.
| Mở thùng rác nhặt chúng ra,
| Trả về một lượt, thế là vừa xong.
:::

Bưu điện trung tâm hài lòng được trọn một ngày. Rồi họ viết rằng theo quy định, thư không có tem cũng là thư hỏng, mà trận bão thì đã làm trôi mất bao nhiêu là tem. Những lá ấy bác phân thư cũng đã ghi lại, vì chuyện gì bác cũng ghi, và thế là có danh sách thứ tư. Hai danh sách cần một bước lùi, ba danh sách cần một bước lùi và một bước tiến. Cứ thế này thì đến bao giờ mới xong?

## Bí mật toán học

> **Tập hợp** $A$ là một nhóm gồm những thứ nào đó, và $\lvert A\rvert$ là số phần tử của $A$. Mọi tập hợp ở đây đều hữu hạn.
>
> **Hợp** $A\cup B$ gồm mọi thứ nằm trong ít nhất một trong hai tập hợp. **Giao** $A\cap B$ gồm mọi thứ nằm trong cả hai.
>
> **Hai tập hợp:** $\lvert A\cup B\rvert=\lvert A\rvert+\lvert B\rvert-\lvert A\cap B\rvert$.
>
> **Ba tập hợp:** cộng số phần tử của ba tập hợp, bớt số phần tử của ba giao của từng cặp tập hợp, rồi cộng số phần tử của $A\cap B\cap C$.
>
> **Phần nằm ngoài:** nếu có tất cả $N$ thứ thì $N-\lvert A\cup B\rvert$ thứ nằm ngoài cả hai tập hợp.
>
> **Các bội:** muốn đếm các bội của $d$ từ $1$ đến $N$, ta chia $N$ cho $d$ rồi bỏ phần dư.

Cách đọc các ký hiệu: $\lvert A\rvert$ đọc là "số phần tử của $A$". Dấu $\cup$ giống cái bát để ngửa, thứ gì cũng rơi vào. Dấu $\cap$ là cái bát úp, chỉ những gì thuộc cả hai tập hợp mới ở lại bên dưới.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| "Hoặc" nghĩa là ít nhất một | Hai vòng dây chờm lên nhau | Biết mình đang đếm cái gì |
| Bớt phần chung một lần | Ba phong bì thưa "Có!" hai lượt | Gộp hai danh sách |
| Trả lại phần chính giữa | Phong bì số 7, đếm ba lần, bớt ba lần | Gộp ba danh sách |
| Bội chung | Ô số 12, vừa đọng nước vừa mất cửa | Tìm phần "cả hai" mà không cần danh sách |
| Điền từ trong ra ngoài | Số 20 trước, rồi số 40 bên cạnh | Kiểm tra lại bằng cách khác |

## Thử nghĩ xem

1. Giả sử các danh sách đã thất lạc, ta chỉ biết trong $175$ lá thư có $102$ lá ướt và $88$ lá rách. Số lá vừa ướt vừa rách ít nhất là bao nhiêu? Nhiều nhất là bao nhiêu?
2. Trong các số từ $1$ đến $30$, có bao nhiêu số chia hết cho $2$, cho $3$ hoặc cho $5$?
3. Ba cặp danh sách có chung $60$, $32$ và $28$ lá, cộng lại là $120$. Có bao nhiêu lá bị đúng hai lỗi?

::: {.answers}
**Lời giải.** 1. Ít nhất $15$, nhiều nhất $88$. Hợp không thể lớn hơn $175$, nên $102+88$ bớt đi phần chung thì nhiều nhất là $175$, vậy phần chung ít nhất là $15$. Phần chung cũng không thể lớn hơn danh sách ngắn hơn, tức là $88$. Cả hai đầu đều có thể xảy ra: $15$ nếu không lá nào lành lặn, $88$ nếu lá rách nào cũng ướt. 2. Có $15+10+6=31$ bội của $2$, $3$ và $5$. Ta bớt các bội của $6$, $10$ và $15$, tức là $5+3+2=10$. Số $30$ là bội của cả ba nên được trả lại. Vậy có $31-10+1=22$ số, và còn lại $8$ số. 3. Có $60$ lá. Mỗi lá trong số $20$ lá bị cả ba lỗi thuộc về cả ba cặp, nên có mặt ba lần trong $120$. Còn lại $120-3\cdot20=60$, chính là $40+12+8$ trong Hình 7.
:::

## Ghi chú lịch sử

**Một trăm người lính già.** Lewis Carroll, người viết chuyện Alice ở xứ sở thần tiên, từng in những câu đố dưới dạng truyện kể trên một tạp chí và trả lời bạn đọc ngay ở đó. Có câu hỏi về một trăm người lính già. Trong số họ, 70 người mất một mắt, 75 người mất một tai, 80 người mất một cánh tay, 85 người mất một chân. Có ít nhất bao nhiêu người mất cả bốn? Mười chín câu trả lời gửi về. Carroll cho in lời giải của một bạn đọc ký tên là Polar Star và nói rằng lời giải ấy hay hơn lời giải của chính ông: có $70+75+80+85=310$ vết thương trên $100$ người, nên nếu mỗi người nhận ba vết thì vẫn còn mười vết, vậy có ít nhất mười người mang đủ bốn. Cũng như trong bản báo cáo đầu tiên của bác phân thư, tổng các danh sách lớn hơn số người, vì một người có tên trong nhiều danh sách.

*Nguồn: Lewis Carroll, "A Tangled Tale", Knot X và phần lời giải, Project Gutenberg.*
