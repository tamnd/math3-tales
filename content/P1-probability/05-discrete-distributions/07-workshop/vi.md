---
title: Nhà rút thăm sau chín giờ
form: 2
quote: "Ai đánh rơi gạo trên sàn nhà tôi thì tự nhặt lấy. Tôi quét được bốn mươi hạt, một con xúc xắc với một cái cúc áo."
by: "Bà quét dọn nhà rút thăm"
---

Mỗi năm một lần, bà thư ký giữ bình xin nghỉ một buổi tối, và phải có người ở lại trông vương miện. Lần này bà đưa chìa khóa cho cô bé Alice. "Gạo trong chạn, thư trong giỏ," bà dặn, "còn con xúc xắc thì ở trong ống cắm ô, chẳng ai biết vì sao." Chín giờ cồng đánh, cửa nào trong thị trấn cũng đóng, ai đang ở nhà rút thăm thì ở lại đó đến sáng.

Thế là Alice và Oliver có một đêm dài, một chiếc bàn và một ngọn đèn. Trang này kể lại những việc hai bạn đã làm, để bạn cũng làm được. Các con số của "một buổi tối" do máy tính gieo, theo cách lặp lại được: chạy lại đúng chương trình ấy thì lại ra đúng những con số ấy. Số của bạn sẽ khác.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: gạo rơi trên 36 ô

Bạn cần một tờ giấy, 54 hạt gạo khô và một cái khay. Kẻ một bảng sáu nhân sáu ô, mỗi ô rộng chừng ba ngón tay, rồi đặt vào khay. Cầm một hạt gạo ngang cằm, nhắm mắt, đưa tay qua lại rồi thả. Hạt nào rơi ra ngoài thì thả lại, còn hạt nằm trên vạch thì tính cho ô chứa phần lớn hơn. Cứ thế cho hết 54 hạt.

Trước khi bắt đầu, bạn hãy đoán: trong 36 ô sẽ có bao nhiêu ô trống?

Nếu tay bạn không ưu ái chỗ nào, mỗi hạt rơi vào một ô cho trước với xác suất $\frac1{36}$. Trung bình mỗi ô có $\frac{54}{36}=1{,}5$ hạt, và số hạt trong một ô có phân phối gần như $\operatorname{Poisson}(1{,}5)$.

| Số hạt trong ô | 0 | 1 | 2 | 3 | 4 | từ 5 trở lên |
|---|---:|---:|---:|---:|---:|---:|
| Số ô, trung bình theo phân phối | 8,0 | 12,0 | 9,0 | 4,5 | 1,7 | 0,7 |
| Số ô, một buổi tối | 9 | 10 | 9 | 6 | 2 | 0 |

![Hình 1. Bảng gạo của buổi tối hôm ấy. Gạo thừa đủ cho mọi ô, vậy mà có chín ô trống. Trong các hình của trang này, mỗi hạt đã được dịch đi một chút trong ô của mình, để không nằm trên vạch hay đè lên hạt khác.](figs/01-vi.svg)

Nếu các ô ở giữa nhiều gạo hơn hẳn các ô ngoài rìa thì tay bạn đã đứng yên một chỗ. Khi ấy xác suất của các ô không bằng nhau, và bảng gạo cho bạn thấy điều đó. Hãy làm lại lần nữa với cơm nguội, hạt nọ dính hạt kia, rồi đếm lại số ô trống.

Bây giờ là một trò chơi. Trên bàn có ba bảng gạo, mỗi bảng 54 hạt. Có một bảng mà từng hạt rơi riêng lẻ, ngẫu nhiên. Một bảng khác do Oliver xếp bằng tay, cố làm sao cho giống ngẫu nhiên. Ở bảng còn lại thì gạo bị ướt, rơi xuống từng cụm. *Bảng nào có từng hạt rơi ngẫu nhiên?* Hãy nói ra trước, rồi mới đếm.

::: {.play #three-boards}
![Hình 2. Ba bảng, mỗi bảng 54 hạt gạo. Chỉ một bảng có từng hạt rơi ngẫu nhiên.](figs/02-vi.svg)

Trên giấy: trước hết hãy đoán bằng mắt. Sau đó đếm số ô trống ở mỗi bảng rồi so với các con số ở trên. Đáp án nằm ở phần "Lời giải", sau các câu đố.
:::

### Thí nghiệm thứ hai: bắt con xúc xắc phải nhớ

Bạn cần một con xúc xắc, giấy kẻ ô và đủ kiên nhẫn cho khoảng 220 lần gieo. Hãy viết tất cả thành một dải dài, gặp mặt sáu thì đánh dấu. Mỗi đoạn của dải, tính đến hết một dấu, là một quãng đợi. Được 36 mặt sáu thì dừng, và bạn có 36 quãng đợi. (Alice gieo, Oliver ghi, còn mèo Euclid hai lần vồ mất con xúc xắc.)

Có bao nhiêu quãng dài hơn 3 lần gieo? Bao nhiêu quãng dài hơn 6 lần, rồi hơn nữa? Với một con xúc xắc cân đối, tỉ lệ những quãng đợi dài hơn $n$ là $(\frac56)^n$.

| Dài hơn bao nhiêu lần gieo | 0 | 3 | 6 | 9 | 12 |
|---|---:|---:|---:|---:|---:|
| Trong 36 quãng, trung bình theo phân phối | 36 | 20,8 | 12,1 | 7,0 | 4,0 |
| Một buổi tối | 36 | 20 | 15 | 10 | 4 |

Giờ mới đến phần thử trí nhớ. Chỉ giữ những quãng dài hơn 6, gạch bỏ sáu lần gieo đầu, rồi coi phần còn lại như một quãng mới. Nếu đợi đến đó mà mặt sáu đã "đến lượt", thì hiếm có phần còn lại nào dài hơn 3 lần gieo. Theo phân phối thì tỉ lệ ấy là $(\frac56)^3\approx0{,}58$, y như lúc mới bắt đầu. Tối hôm ấy, tính từ đầu thì 20 trên 36 quãng dài hơn 3 lần gieo, còn sau sáu lần hụt thì 10 trên 15 phần còn lại dài hơn 3 lần gieo. Tức là 0,56 và 0,67. Số 0,67 có xa 0,58 quá không? Với tỉ lệ trong 15 quãng đợi, độ lệch chuẩn là $\sqrt{0{,}58\cdot0{,}42/15}\approx0{,}13$. Lệch 0,09 như thế chẳng có gì lạ.

![Hình 3. 36 quãng đợi của buổi tối, xếp theo độ dài. Bên phải vạch là phần còn lại sau sáu lần gieo hụt.](figs/03-vi.svg)

Cũng dải ấy còn trả lời được một câu hỏi khác mà không phải gieo thêm: gieo mười lần thì được mấy mặt sáu? Dải của buổi tối ấy có 240 lần gieo. Alice cắt dải thành 24 đoạn, mỗi đoạn mười lần, rồi đếm số mặt sáu trong từng đoạn. Con xúc xắc vẫn thế, nhưng tấm thẻ bây giờ là $\operatorname{Bin}(10,\frac16)$.

| Số mặt sáu trong mười lần gieo | 0 | 1 | 2 | từ 3 trở lên |
|---|---:|---:|---:|---:|
| Trong 24 đoạn, trung bình theo phân phối | 3,9 | 7,8 | 7,0 | 5,4 |
| Một buổi tối | 2 | 12 | 6 | 4 |

### Thí nghiệm thứ ba: thư nhiều gấp đôi

Trong truyện về những bức thư, bà thư ký đã treo sáu cái móc. Trung bình mỗi sáng có 2,5 bức thư, và trong 1000 buổi sáng vẫn có khoảng 14 buổi có thư rơi xuống sàn. Giả sử bà muốn chặt chẽ hơn: trong 1000 buổi sáng, nhiều nhất 10 buổi có thư dưới sàn, mà cũng không treo thừa cái móc nào.

*Với trung bình 2,5 thì bà cần mấy cái móc? Và nếu thư nhiều gấp đôi, trung bình 5 bức, thì bà có cần số móc gấp đôi không?* Hãy đoán câu thứ hai trước khi thử.

::: {.play #enough-hooks}
![Hình 4. Trung bình 2,5 và sáu cái móc. Các cột màu cam ứng với những buổi sáng có thư rơi xuống sàn.](figs/04-vi.svg)

Trên giấy: bắt đầu từ $e^{-2{,}5}\approx0{,}0821$, rồi nhân lần lượt với $\frac{2{,}5}1$, $\frac{2{,}5}2$, $\frac{2{,}5}3$ và cứ thế tiếp. Cộng dồn các dòng cho đến khi tổng ít nhất là 0,99. Số thứ tự của dòng cuối, tính từ dòng 0, là số móc cần treo. Với trung bình 5 thì bắt đầu từ $e^{-5}\approx0{,}00674$ rồi nhân với $\frac51$, $\frac52$, $\frac53$.
:::

## Câu đố

1. Một cuộc đố vui có mười câu, mỗi câu chỉ trả lời có hoặc không. Ai trúng ít nhất tám câu thì được một chiếc vương miện giấy. Oliver để đồng xu trả lời hộ. Xác suất cậu được vương miện là bao nhiêu?
2. Trung bình phải đợi 6 lần gieo mới có mặt sáu. Có người cược rằng mặt sáu sẽ đến trong bốn lần đầu. Cược như thế có thiệt không?
3. Trong ngăn kéo có bốn chiếc tất đỏ và bốn chiếc tất xanh. Bạn lấy hai chiếc trong bóng tối. Khả năng được hai chiếc cùng màu có bằng khả năng được hai chiếc khác màu không? Còn nếu bỏ chiếc thứ nhất trở lại ngăn kéo rồi mới lấy tiếp thì sao?
4. Mỗi sáng phố Đèn Lồng được làm vua với xác suất $\frac1{50}$. Trong 50 buổi sáng, không lần nào hay đúng một lần, bên nào dễ xảy ra hơn? Với bao nhiêu buổi sáng thì hai bên bằng nhau?
5. Bạn gieo xúc xắc cho đến mặt sáu thứ hai. Mặt sáu ấy dễ đến ở lần gieo thứ 6 hơn, hay ở lần gieo thứ 7 hơn?
6. Một chiếc bánh cắt thành 50 miếng. Phải cho vào bánh bao nhiêu quả nho khô, để xác suất miếng của bạn không có quả nào nhiều nhất là $\frac1{100}$?
7. Trung bình mỗi sáng nhà vua nhận 2,5 bức thư, còn bà thư ký nhận 1,5 bức. Mọi người viết không hẹn nhau, và ai cũng ít khi viết. Tổng số thư có phân phối nào? Xác suất để một buổi sáng không có bức nào là bao nhiêu?
8. Tấm thẻ nào, hay không tấm nào? (a) Số lá đỏ trong 13 lá bài chia ra từ bộ 52 lá, trong đó có 26 lá đỏ. (b) Số người có sinh nhật đúng hôm nay trong một ngôi làng 730 người. (c) Số buổi sáng phải đợi cho đến khi cả 50 phố đều đã làm vua ít nhất một lần. (d) Số lần gieo cho đến mặt sáu thứ năm.

::: {.answers}
**Lời giải.**

1. Có $2^{10}=1024$ dãy câu trả lời, xác suất như nhau. Trong đó $\binom{10}8+\binom{10}9+\binom{10}{10}=45+10+1=56$ dãy trúng ít nhất tám câu. Xác suất là $\frac{56}{1024}\approx0{,}055$.
2. Không. Người ấy chỉ thua khi cả bốn lần đều hụt, với xác suất $(\frac56)^4\approx0{,}482$. Xác suất thắng là khoảng $0{,}518$. Trung bình lên đến 6 là vì có những quãng đợi rất dài.
3. Có $\binom82=28$ cặp, trong đó $\binom42+\binom42=12$ cặp cùng màu. Tỉ lệ là $\frac37$, chưa đến một nửa, vì chiếc thứ nhất đã lấy đi một chiếc của màu mình. Nếu bỏ chiếc ấy trở lại thì xác suất đúng bằng $\frac12$.
4. Từ không lần nào sang đúng một lần, ta nhân với $\frac n1\cdot\frac1{49}$. Với $n=50$ thừa số ấy là $\frac{50}{49}$, nên đúng một lần dễ xảy ra hơn một chút (0,372 so với 0,364). Với $n=49$ thì hai bên bằng nhau.
5. Hai xác suất bằng nhau, khoảng 0,067. Từ lần 6 sang lần 7, mặt sáu thứ nhất có 6 chỗ thay vì 5 chỗ, tức là thừa số $\frac65$. Đồng thời có thêm một lần hụt, tức là thừa số $\frac56$.
6. Với trung bình $m$, xác suất ấy vào khoảng $e^{-m}$, và xuống đến $\frac1{100}$ khi $m\approx4{,}61$. Như vậy cần khoảng 230 quả. (Tính chính xác thì $0{,}98^n\le0{,}01$ khi $n\ge228$.)
7. $\operatorname{Poisson}(4)$. Ta có thể coi mọi bức thư có thể có, gửi vua hay gửi bà thư ký, là một đám đông lớn gồm những phép thử độc lập có xác suất nhỏ, và khi ấy chỉ còn lại con số trung bình. Xác suất để một buổi sáng không có thư là $e^{-2{,}5}\cdot e^{-1{,}5}=e^{-4}\approx0{,}018$.
8. (a) $\operatorname{Hyp}(52,26,13)$. (b) $\operatorname{Bin}(730,\frac1{365})$, nếu ngày nào cũng có xác suất như nhau và trong làng không có ai sinh đôi. Phân phối này gần như $\operatorname{Poisson}(2)$. (c) Không tấm nào trong sáu tấm. Cứ thêm một phố đã làm vua thì xác suất gặp phố mới lại nhỏ đi. Tuy vậy đây là tổng của nhiều quãng đợi, nên trung bình là $\frac{50}{50}+\frac{50}{49}+\cdots+\frac{50}1\approx225$ buổi sáng. (d) $\operatorname{NegBin}(5,\frac16)$.

*Ba bảng gạo.* Bảng C là bảng ngẫu nhiên. Bảng này có 7 ô trống, và phương sai của 36 số đếm là 1,25. Theo phân phối Poisson thì trung bình có 8 ô trống. Còn phương sai thì tấm thẻ chính xác là $\operatorname{Bin}(54,\frac1{36})$, cho $54\cdot\frac1{36}\cdot\frac{35}{36}\approx1{,}46$, và tấm thẻ Poisson cho gần như thế, 1,5. Ở bảng A gạo bị ướt: 22 ô trống, phương sai 4,25. Bảng B là của Oliver. Cậu không để ô nào trống, cũng không cho ô nào quá hai hạt, và phương sai chỉ có 0,25.

*Những cái móc.* Với trung bình 2,5 bà cần 7 cái móc, và khi ấy trong 1000 buổi sáng chỉ còn khoảng 4 buổi thiếu móc. Với trung bình 5 bà cần 11 cái, chưa đến 14. Với trung bình 10 bà cần 18 cái. Trung bình tăng gấp đôi, nhưng độ lệch chuẩn $\sqrt\lambda$ chỉ tăng $\sqrt2\approx1{,}41$ lần. Số móc dự trữ thêm bên trên trung bình là 4,5, rồi 6, rồi 8. Phần dự trữ ấy cũng tăng theo trung bình, nhưng chậm hơn.
:::

## Sổ tay của cả chương

Bốn giờ sáng, Alice viết cả chương gọn vào một trang. Oliver giữ ngọn đèn, còn con mèo ngồi lên tờ giấy.

| Truyện | Câu hỏi | Phân phối và trung bình | Hình ảnh để nhớ | Lời dặn |
|---|---|---|---|---|
| Ba mươi buổi sáng | Bao nhiêu lần thành công trong $n$ phép thử? | $\operatorname{Bin}(n,p)$, $np$ | Những dải ô nặng bằng nhau | Trung bình khác với xác suất được ít nhất một lần |
| Đợi | Lần thành công đầu tiên ở phép thử thứ mấy? | $\operatorname{Geom}(p)$, $\frac1p$ | Chiếc ghế bên cái bình hay quên | Không có gì là "đến lượt" |
| Thăm không trả lại | Trong một nắm có bao nhiêu lá đánh dấu? | $\operatorname{Hyp}(N,K,n)$, $n\frac KN$ | Chiếc kiệu có bảy tay cầm | Chỗ nào cũng như nhau, nhưng không độc lập |
| Điều hiếm | Bao nhiêu, khi nhiều người có thể mà ít người làm? | $\operatorname{Poisson}(\lambda)$, $\lambda$ | Cầu thang có thừa số $\frac\lambda k$ | Từng xác suất phải nhỏ, và không ai rủ ai |
| Nho khô, sao băng | Bao nhiêu ở một chỗ, hay trong một giờ? | $\operatorname{Poisson}(\lambda t)$, $\lambda t$ | Một giờ cắt thành từng khoảng ngắn | Có chỗ dồn lại là chuyện thường, nhất là khi ta nhìn nhiều chỗ |
| Những tấm thẻ | Phân phối nào đây? | Ba câu hỏi | Sáu tấm thẻ và những cánh cửa nối chúng | Có những phép đếm không có thẻ |

Dưới bảng, cô viết điều gắn cả trang lại với nhau: đằng sau mỗi tấm thẻ trong sáu tấm đều có một dãy phép thử có hai kết quả. Ta có thể đếm số lần thành công, hoặc đếm cho đến khi thành công. Lá thăm có thể được trả lại, hoặc không. Và nếu phép thử thì nhiều mà xác suất thì tí hon, chỉ còn lại con số trung bình.

::: {.verse}
**Trước khi lấy thẻ**

| Bao nhiêu khác với bao giờ:
| Đếm thì có hạn, đợi chờ thì không.
| Rút rồi có thả vào trong?
| Thả rồi, bình khuấy là xong, nhớ gì!
| Giữ thì lá trước vừa đi,
| Lá sau xác suất tức thì đổi thay.
| Người đông, thư hiếm xưa nay,
| Có trung bình sẵn trong tay là vừa.
| Thẻ treo đủ sáu, chẳng thừa,
| Có điều đếm được mà chưa thẻ nào.
:::

## Cánh cửa tiếp theo

Buổi sáng, sương đọng trắng ngoài cửa sổ, và bà thư ký trở về, vui vẻ hẳn. Bà đếm lá thăm, đủ 500, rồi đếm móc. Bà không hỏi gì đến gạo. Alice và Oliver băng qua quảng trường sang quán trà, vì ở đó người ta không phiền lòng nếu khách cả đêm chưa ngủ.

Bà chủ quán vừa bắc chiếc ấm đồng lên bếp. Bên cạnh ấm có một ngọn đèn nhỏ đang cháy.

"Bao lâu thì nước reo ạ?" Oliver hỏi. Cậu đã cầm sẵn bút chì và đang tìm các phép thử. Mỗi phút một phép thử chăng? Nếu thế, ấm nước chỉ được reo vào phút chẵn. Mỗi giây một phép thử? Với sao băng hai bạn đã làm như thế, rồi lại phải cắt nhỏ hơn, nhỏ hơn nữa.

![Hình 5. Sáu chiếc hộp để đếm, và một trục để đo thời gian. Trên trục, giữa hai chỗ bất kỳ luôn còn một chỗ nữa.](figs/05-vi.svg)

Cậu đặt bút xuống. Đứng trước bức tường thẻ, ta hỏi được xác suất để có đúng 3. Nhưng xác suất để ấm nước reo sau đúng ba phút, không sớm hơn hay muộn hơn lấy một chớp mắt, là bao nhiêu? Alice nhìn ngọn đèn. Đèn đã cháy suốt một năm, và chẳng ai nói được bao giờ nó tắt. Vương miện thì đếm được. Còn quãng thời gian cho đến khi một điều xảy ra thì mô tả thế nào?
