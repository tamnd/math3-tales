---
title: Điệu nhảy và chiếc đồng hồ
form: 2
quote: "Người ta bảo gõ mấy tiếng thì tôi gõ bấy nhiêu. Ai muốn phàn nàn, xin gặp chiếc chìa khóa."
by: "Chiếc đồng hồ trên tường"
---

Tối nào trong trường dạy nhảy cũng có hai thứ chạy vòng tròn, và cho đến hôm nay chưa ai hỏi xem chúng có quen nhau không.

Một là chiếc kim của đồng hồ treo tường. Mặt đồng hồ có mười hai giờ, từ 0 đến 11, vì chỗ người khác ghi 12 trên đỉnh thì trường ghi 0. Mỗi lần nhích, kim thêm một giờ. Hai là vũ công số 2 trên mặt số mười ba phiến đá. Anh xuất phát ở phiến 1, mỗi nhịp nhân với 2, bỏ đi những vòng mười ba trọn vẹn, và sau mười hai nhịp thì về đến nhà. Bên này cộng, bên kia nhân. Vậy mà cả hai cùng có mười hai chỗ, và cả hai cùng quay về chỗ bắt đầu.

Trong sảnh treo ổ khóa có hai chiếc đĩa tròn, còn chiếc chìa khóa bạc thì Oliver vẫn giữ. Cậu xếp mười hai phiến đá lên đĩa bên trái, mười hai giờ lên đĩa bên phải, rồi đẩy hai đĩa sát vào nhau cho mỗi chỗ bên này chạm một chỗ bên kia. Cậu xếp gọn gàng hết mức: 1 cạnh 1, 2 cạnh 2, cho đến 11. Còn thừa phiến 12 và giờ 0. Cậu ghép luôn hai kẻ lẻ loi ấy với nhau, trong lòng hơi áy náy.

Chìa không xoay. Nó kêu ken két.

## Hai điệu nhảy giống nhau ở chỗ nào

Muốn biết vì sao chìa kẹt, trước hết phải xem mỗi bên làm được những gì.

| | Đồng hồ | Điệu nhảy |
|---|---|---|
| Gồm có | các giờ từ 0 đến 11 | các phiến từ 1 đến 12 |
| Ghép hai thành một | cộng, bỏ đi các vòng 12 | nhân, bỏ đi các vòng 13 |
| Ghép vào mà chẳng đổi gì | giờ 0 | phiến 1 |
| Muốn gỡ số 5 | dùng 7, vì $5+7=12$ | dùng 8, vì $5\cdot8=40=3\cdot13+1$ |

Bốn dòng, và dòng nào hai bên cũng có. Một tập hợp có quy tắc ghép như thế gọi là một **nhóm**: ghép hai phần tử của nhóm thì được một phần tử của chính nhóm ấy, có một phần tử ghép vào chẳng đổi gì, phần tử nào cũng gỡ được, và trong $a\cdot b\cdot c$ thì ghép cặp nào trước cũng ra như nhau. Chỉ cần có vậy. Ngày thường, mấy người đứng túm tụm một góc đã là một nhóm. Ở đây đứng cạnh nhau thôi thì chưa đủ, phải có quy tắc ghép.

Điều kiện nào cũng có việc của mình. Thử cho phiến 0 nhập bọn với mười hai phiến kia xem: 0 nhân với gì cũng ra 0, và không ai gỡ được nữa. Thế là hết nhóm. Nhờ vậy mà con mèo Euclid ngủ trên phiến ấy chẳng bị ai quấy rầy.

## Đừng ghép theo tên

Bây giờ thì thấy được Oliver sai ở đâu. Theo cách xếp của cậu, giờ 1 nằm cạnh phiến 1. Cho kim nhích một giờ, hai lần liền, kim chỉ giờ 2. Nhân với phiến 1, hai lần liền, ta vẫn đứng ở phiến 1. Đồng hồ đã chạy mà điệu nhảy đứng yên, hai chiếc đĩa làm sao quay cùng nhau được. Phiến 1 trông giống số 1 của đồng hồ, nhưng công việc của nó là công việc của số 0. "Cháu ghép những cái tên giống nhau", giáo sư Abel nói. Ông đến vì nghe tiếng ken két. "Hãy hỏi xem ai làm việc gì."

![Hình 1. Bên trái là cách xếp của Oliver: giờ 1 cạnh phiến 1. Bên phải là cách xếp làm chìa xoay: giờ 0 cạnh phiến 1, giờ 1 cạnh phiến 2.](figs/01-vi.svg)

Kẻ chẳng đổi gì phải nằm cạnh kẻ chẳng đổi gì: giờ 0 cạnh phiến 1. Còn những chỗ khác? Nếu đặt giờ 1 cạnh phiến 2 thì mọi chỗ còn lại đã được định sẵn. Thêm một giờ bên đồng hồ phải ứng với một lần nhân đôi bên mặt số. Thế nên giờ 2 đi với phiến 4, giờ 3 với phiến 8, giờ 4 với phiến 3, và giờ $k$ đi với phiến $2^k$. Đó chính là bảng nhịp trên tường phòng thay đồ, tấm bảng ghi chỉ số của từng phiến.

Cô bé Alice đem ra thử. Giờ 3 và giờ 4 cộng lại thành giờ 7. Nằm cạnh hai giờ ấy là phiến 8 và phiến 3, mà $8\cdot3=24$ tức là phiến 11. Nằm cạnh giờ 7 cũng đúng là phiến 11. Cộng trước rồi mới sang bên phiến đá, hay sang trước rồi mới nhân, đằng nào cũng đến một chỗ. Với hai giờ bất kỳ cũng phải như thế, vì $i$ lần nhân đôi rồi thêm $j$ lần nhân đôi là $i+j$ lần nhân đôi.

Oliver tra chìa lần nữa. Chìa xoay, kêu một tiếng tách mà Alice rất thích. Hai nhóm có hai chiếc đĩa khớp được với nhau như vậy, mỗi phần tử bên này nằm cạnh đúng một phần tử bên kia, gọi là hai nhóm **đẳng cấu**. "Đẳng" là bằng nhau, "cấu" là cấu trúc: khác tên mà cùng một khung xương.

Rồi xảy ra một chuyện chẳng sách nào ghi. Hai chiếc đĩa đã ăn vào nhau, mà đồng hồ trên tường lại nối với ổ khóa. Thế là đồng hồ thôi gõ số giờ và bắt đầu gõ số của phiến đá.

::: {.verse}
**Chiếc đồng hồ gõ theo phiến đá**

| Một giờ chuông gõ hai lần,
| Hai giờ gõ bốn, lan dần tiếng vang.
| Ba giờ tám tiếng rộn ràng,
| Bốn giờ ba tiếng, gọn gàng rồi thôi.
|
| Nghe chuông, bà bếp rụng rời:
| "Ba giờ lúc nãy qua rồi còn đâu!
| Trà chiều tôi uống đã lâu,
| Hay trời sắp sáng? Phải mau nhóm lò!"
:::

## Một đồng hồ cho nhiều mặt số

Một nhóm gọi là **nhóm cyclic** nếu trong nhóm có một phần tử mà chỉ cần ghép nó với chính nó, hết lần này đến lần khác, là gặp đủ mọi phần tử còn lại. Phần tử ấy gọi là **phần tử sinh**. Trên đồng hồ, giờ 1 là một phần tử sinh. Trên mặt số, phần tử sinh chính là cái mà lâu nay ta gọi là căn nguyên thủy. Trên mười ba phiến có bốn người như vậy là 2, 6, 7 và 11, nên có bốn cách ghép đĩa làm chìa xoay, và bốn tấm bảng nhịp.

Có phần tử sinh trong tay là có một chiếc đồng hồ. Gọi cấp của nó, tức số bước cho đến khi về nhà, là $m$. Ta đếm bước của nó, và cả nhóm hiện ra như một đồng hồ $m$ giờ. Vì thế hai nhóm cyclic có cùng một số hữu hạn phần tử thì luôn đẳng cấu. Các phần tử khả nghịch của 5, theo thứ tự vũ công số 2 ghé qua, là 1, 2, 4, 3. Các phần tử khả nghịch của 10, theo thứ tự vũ công số 3 ghé qua, là 1, 3, 9, 7. Tên thì khác, nhưng cả hai là chiếc đồng hồ bốn giờ. Biết gì về bên này là biết luôn về bên kia. Chẳng hạn ở giờ 2 có người duy nhất về nhà sau đúng hai bước: trên mặt số 5 đó là 4, trên mặt số 10 đó là 9.

![Hình 2. Ở giữa là đồng hồ bốn giờ. Bên trái là các phần tử khả nghịch của 5, bên phải là của 10. Chỗ giống nhau làm việc giống nhau.](figs/02-vi.svg)

## Bốn phần tử mà chẳng thành đồng hồ

Oliver kết luận: có bốn phần tử thì ắt là đồng hồ bốn giờ. Cậu liền đặt lên đĩa mặt số 8, có các phần tử khả nghịch là 1, 3, 5 và 7. Đó chính là mặt số hôm nọ đã làm cậu phải đi lấy bơ. Hôm nay chìa lại từ chối.

Có một cách nhận ra điều ấy mà không cần chìa: đếm xem trong bốn phần tử, mỗi cấp có bao nhiêu.

| Bốn phần tử | Cấp 1 | Cấp 2 | Cấp 4 |
|---|---:|---:|---:|
| đồng hồ bốn giờ | 1 | 1 | 2 |
| phần tử khả nghịch của 5 | 1 | 1 | 2 |
| phần tử khả nghịch của 10 | 1 | 1 | 2 |
| phần tử khả nghịch của 8 | 1 | 3 | 0 |

Hai đĩa mà khớp thì hai phần tử nằm cạnh nhau phải cần số bước như nhau. Trên mặt số 8 chẳng ai cần đến bốn bước, nên giờ 1 của đồng hồ không tìm được ai để đứng cạnh.

Dù vậy, bốn phần tử khả nghịch của 8 vẫn có trật tự riêng, giống như hai công tắc đèn. Cho 3 nghĩa là "bấm công tắc trái", 5 nghĩa là "bấm công tắc phải". Khi ấy 7 là bấm cả hai, vì $3\cdot5=15$ tức là 7, còn 1 là chẳng bấm gì. Bấm một công tắc hai lần thì đèn lại như cũ.

![Hình 3. Các phần tử khả nghịch của 8 là hai công tắc. Bóng vàng là đèn sáng. Bấm hai lần thì trở lại 1.](figs/03-vi.svg)

Lên đến 16, 32 và các tầng cao hơn của ngọn tháp số hai, các phần tử khả nghịch gồm một công tắc và một đồng hồ. Đồng hồ chạy 1, 5, 25 và tiếp tục như thế, còn công tắc thì đưa ta sang phía bên kia phiến 0. Với một mặt số bất kỳ, ta lấy cho mỗi lũy thừa nguyên tố một bàn chân, và các phần tử khả nghịch trở thành một dãy đồng hồ như vậy đặt cạnh nhau, trong đó công tắc là đồng hồ hai giờ. Hồi chuông chung cho tất cả, tức hàm Carmichael, là bội chung nhỏ nhất của các số giờ. Các phần tử khả nghịch là một chiếc đồng hồ duy nhất khi và chỉ khi hồi chuông ấy chờ đủ số nhịp bằng số phần tử khả nghịch.

## Những chiếc vòng nằm trong đồng hồ

Ta nhìn lại đồng hồ mười hai giờ. Bước mỗi lần ba giờ thì ghé 0, 3, 6 và 9: một đồng hồ nhỏ nằm trong đồng hồ lớn. Tương tự có một vòng sáu giờ, một vòng ba giờ, một vòng hai giờ, và giờ 0 đứng một mình. Mỗi ước $d$ của 12 có đúng một vòng $d$ giờ, và có đúng $\varphi(d)$ giờ đi hết cả vòng ấy khi được cộng nhiều lần. Đây chính là buổi điểm danh ở phòng treo áo: $1+1+2+2+2+4=12$. Nhóm cyclic nào cũng là đồng hồ, nên đếm một lần là đủ cho tất cả.

![Hình 4. Sáu chiếc vòng trong đồng hồ mười hai giờ. Màu cam là những giờ đi hết cả vòng khi được cộng nhiều lần.](figs/04-vi.svg)

Điều này còn dùng được theo chiều ngược lại. Khi chứng minh rằng mặt số nguyên tố nào cũng có căn nguyên thủy, ta chỉ dùng đúng một điều: ở đó phương trình $x^d=1$ có nhiều nhất $d$ nghiệm. Nơi nào cộng, trừ, nhân được, và gỡ được phép nhân với mọi số khác 0, thì điều ấy vẫn đúng. Một thế giới số như thế gọi là một **trường**, chỉ trùng tên với trường dạy nhảy thôi. Lý lẽ cũng giữ nguyên. Với mỗi $d$ có nhiều nhất $\varphi(d)$ phần tử cấp $d$. Tất cả các chỗ ấy cộng lại vừa đúng bằng số phần tử, nên không chỗ nào được bỏ trống, kể cả chỗ dành cho người đi trọn vòng. Vì thế, nếu hữu hạn số khác 0 của một trường làm thành một nhóm với phép nhân thì chúng luôn là một chiếc đồng hồ. Mặt số 8 thì không phải là một trường: 2, 4 và 6 không gỡ được, và $x^2=1$ có tới bốn nghiệm thay vì hai.

Một trường như thế là các số phức, tức các điểm của mặt phẳng. Nhân với một điểm trên đường tròn bán kính 1 nghĩa là quay quanh tâm. Mười hai nghiệm của $z^{12}=1$ là mười hai đỉnh cách đều nhau, và nhân với đỉnh đầu tiên sau số 1 là quay một phần mười hai vòng. Đó chính là mặt chiếc đồng hồ. Oliver có thể đem nó treo lên tường.

![Hình 5. Mười hai đỉnh trên đường tròn. Ở mỗi đỉnh ghi giờ, phía ngoài ghi phiến đá đi với giờ ấy trên mặt số mười ba. Quay một phần mười hai vòng ứng với nhân đôi.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ hai chiếc đĩa đến một chiếc đồng hồ.](figs/06-vi.svg)

::: {.verse}
**Hai điệu nhảy**

| Bên này thêm một, thong dong,
| Bên kia nhân mãi, lượn vòng trên sân.
| Nhìn qua tưởng chẳng họ gần,
| Khác như cái cửa với cân đường phèn.
|
| Chìa xoay, hai đĩa thành quen,
| Bước chung một nhịp, kề bên nhau hoài.
| Ai còn thấy khác, xin mời
| Nhìn xem họ nhảy, đừng soi bảng tên.
:::

Nửa đêm, đồng hồ gõ một tiếng, vì giờ 0 nằm cạnh phiến 1. Cả trường tưởng đã một giờ sáng, bèn đi ngủ. Ngoài sân, bữa tiệc còn để lại vài thứ: một bộ bài, một cuộn chỉ, một viên phấn và hai chiếc khay. Alice nhặt bộ bài lên và bắt đầu chia. Liệu có thể thấy điệu nhảy ngay trong hai bàn tay mình không?

## Bí mật toán học

> **Nhóm.** Nhóm là một tập hợp cùng một phép toán ghép hai phần tử thành một phần tử của tập hợp, sao cho $(ab)c=a(bc)$, có một phần tử $e$ với $ea=ae=a$, và mỗi $a$ có một nghịch đảo. Nhóm là **cyclic** nếu có một phần tử $g$, gọi là **phần tử sinh**, mà các lũy thừa của nó là toàn bộ nhóm.
>
> **Căn nguyên thủy.** Căn nguyên thủy modulo $n$ là phần tử sinh của nhóm $(\mathbb Z/n\mathbb Z)^\times$ các phần tử khả nghịch. Nhóm này cyclic khi và chỉ khi $n=2,4,p^k,2p^k$ với $p$ là số nguyên tố lẻ.
>
> **Chỉ số là một đẳng cấu.** Nếu $g$ là căn nguyên thủy thì các phần tử khả nghịch với phép nhân khớp với các số modulo $\varphi(n)$ với phép cộng:
>
> $$g^i\longleftrightarrow i,\qquad g^i\cdot g^j=g^{i+j}.$$
>
> **Đồng hồ ở khắp nơi.** Mọi nhóm cyclic có $m$ phần tử đều đẳng cấu với nhau, và có đúng $\varphi(d)$ phần tử cấp $d$ với mỗi ước $d$ của $m$. Mỗi nhóm hữu hạn gồm các phần tử khác 0 của một trường, với phép nhân, là nhóm cyclic.

$\mathbb Z/n\mathbb Z$ là mặt số $n$ phiến, còn dấu nhân nhỏ ở trên cho biết chỉ lấy các phần tử khả nghịch. Số phần tử của một nhóm cũng gọi là cấp của nhóm. Một từ mà hai nghĩa: nhóm cyclic cấp 12 có một phần tử sinh cấp 12. Hồi chuông $\lambda_C(n)$ gọi là số mũ của nhóm.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nhóm | Bốn dòng đúng cho cả đồng hồ lẫn điệu nhảy | Chứng minh một lần cho nhiều thứ |
| Đẳng cấu | Hai chiếc đĩa quay cùng nhau | Đổi phép nhân thành phép cộng và ngược lại |
| Phần tử chẳng đổi gì | Giờ 0 cạnh phiến 1 | Tìm đúng cách ghép đĩa |
| Nhóm cyclic | Một đồng hồ cho mặt số 5 và mặt số 10 | Hiểu một nhóm là hiểu mọi nhóm cùng cỡ |
| Phần tử khả nghịch của 8 | Hai công tắc đèn | Bốn phần tử chưa chắc là đồng hồ |
| Nhóm trong một trường | Mười hai đỉnh trên đường tròn | Vì sao mặt số nguyên tố có người quét hết sân |

## Thử nghĩ xem

1. Các phần tử khả nghịch của 7 và của 14 cùng là đồng hồ sáu giờ. Cho vũ công số 3 nhảy trên cả hai mặt số. Phần tử nào của 14 nằm cạnh số 6 của mặt số 7?
2. Các phần tử khả nghịch của 12 là 1, 5, 7 và 11. Chúng là một đồng hồ hay hai công tắc?
3. Trên đồng hồ mười hai giờ, những giờ nào khi được cộng nhiều lần sẽ ghé đủ mọi giờ? Chúng liên quan gì đến các vũ công số 2, 6, 7 và 11?

::: {.answers}
**Lời giải.** 1. Trên 7, vũ công số 3 đi 1, 3, 2, 6, 4, 5. Trên 14, đường đi là 1, 3, 9, 13, 11, 5. Số 6 ở giờ 3, và ở giờ ấy bên kia là 13. 2. Hai công tắc: $5^2=25$, $7^2=49$ và $11^2=121$ đều là 1 trên mặt số này, nên có ba phần tử cấp 2, và $5\cdot7=35$ là 11. 3. Các giờ 1, 5, 7 và 11, tức các giờ nguyên tố cùng nhau với 12. Nằm cạnh chúng là các phiến 2, 6, 11 và 7, bốn phần tử sinh.
:::

## Ghi chú lịch sử

**Một định nghĩa đến quá sớm.** Năm 1854, Arthur Cayley viết hai bài báo trong đó nhóm chỉ là một tập hợp có phép nhân, cho bằng một cái bảng, và chẳng ai phải nói các phần tử là thứ gì. Ý ấy đi trước thời đại khá xa nên ít người để tâm. Năm 1878 Cayley trở lại với bốn bài nữa, và lần này đã đúng lúc. Trường dạy nhảy cũng gặp chuyện như thế, chỉ nhỏ hơn: cách ghép đúng đã nằm sẵn trong ổ khóa từ buổi tối có miếng bơ, mà đến hôm nay mới có người hỏi nó nghĩa là gì.

*Nguồn: J. J. O'Connor và E. F. Robertson, "The development of group theory", MacTutor History of Mathematics Archive.*

**Chiếc đồng hồ được đặt tên.** Các nhóm này có từ lâu trước khi có tên gọi. Bộ sưu tập "Earliest Known Uses of Some of the Words of Mathematics" tìm thấy chữ "cyclical group" trong một bài của Cayley năm 1891, và "cyclic group" trong một cuốn sách của J. Harkness và F. Morley năm 1898. Chữ ấy bắt nguồn từ chữ vòng tròn trong tiếng Hy Lạp. Gauss đã làm việc với các lũy thừa của căn nguyên thủy từ gần một trăm năm trước đó mà chẳng cần đến chữ này. Người ta có thể chạy quanh sân rất lâu trước khi có ai viết lên cổng rằng trong ấy đang làm gì.

*Nguồn: "Earliest Known Uses of Some of the Words of Mathematics (C)", MacTutor History of Mathematics Archive.*
