---
title: Cậu bé và đám khói
form: 2
---

Anh điện báo viên chưa từ chối bức ảnh nào bao giờ, vì đến tận chiều hôm ấy vẫn chưa có ai nhờ anh gửi ảnh.

Hôm ấy là ngày hội mùa hè. Cô Eleanor vác máy ảnh lên ngọn đồi phía bắc và chụp gọn cả thị trấn vào một tấm: những mái nhà đỏ, con sông, con đường lát đá, ngọn hải đăng trắng. Đằng trước là Oliver đang thả diều. Một tờ báo lớn bên kia dãy núi muốn in tấm ảnh ngay tối nay. Anh điện báo viên sẵn lòng thôi. Anh lấy tờ mẫu điện, chấm bút vào mực rồi hỏi tấm ảnh nói gì, xin đọc cho anh từng chữ và từng số.

Tấm ảnh nói nhiều lắm. Một tấm ảnh không màu là một bảng số. Người ta chia ảnh thành những ô vuông nhỏ gọi là điểm ảnh, và mỗi điểm ảnh có một số cho biết chỗ ấy sáng đến đâu, từ $0$ là đen đến $255$ là trắng. Tấm ảnh của cô Eleanor có $120$ hàng và $160$ cột, tức là $19\,200$ con số.

![Hình 1. Tấm ảnh chụp từ ngọn đồi phía bắc. Bên phải là 64 con số trong khung nhỏ, chỗ mái nhà, bức tường và ô cửa sổ gặp nhau.](figs/01-vi.svg)

Anh điện báo viên mỗi giây gửi được hai số, và không ai giục được anh nhanh hơn. Gửi cả bảng thì mất hai giờ bốn mươi phút. Thế mà năm giờ là đường dây phải nhường cho đường sắt, còn bây giờ đã bốn rưỡi.

## Mảnh thứ nhất

"Vậy ta chỉ gửi những mảnh nặng thôi," cô bé Alice nói.

Một mảnh của tấm ảnh cũng làm y như một mảnh của thung lũng Ngăn Nắp. Có một dải $120$ số cho mép trái, một dải $160$ số cho mép trên và một trọng số. Muốn biết một điểm ảnh sáng bao nhiêu thì nhân ba số với nhau: trọng số, số ở đầu hàng bên trái và số ở đầu cột phía trên. Vậy chỉ cần $120+160+1=281$ con số là đã nói được một điều gì đó về cả $19\,200$ điểm ảnh.

Dĩ nhiên không phải muốn nói gì cũng được. Trong một mảnh, hàng nào cũng giống hàng nào, chỉ sáng hơn hoặc tối hơn. Nhìn mảnh nặng nhất của tấm ảnh thì thấy ngay. Phía trên có một dải sáng, đó là bầu trời, phía dưới là những dải tối hơn. Ta biết được rằng trời đang ban ngày, thế thôi.

![Hình 2. Mảnh nặng nhất. Mỗi điểm ảnh là tích của số trên dải bên trái, số trên dải phía trên và trọng số.](figs/02-vi.svg)

Các mảnh sau sửa chỗ còn sai, mảnh sau sửa ít hơn mảnh trước. Cộng năm mảnh đầu thì đã có nhà. Đến mảnh thứ mười, ngọn hải đăng đứng vững vàng và có thể đếm được cửa sổ.

![Hình 3. Tổng của 1, 5, 10 và 20 mảnh đầu tiên.](figs/03-vi.svg)

Anh điện báo viên lập bảng tính. Độ lệch điển hình vẫn tính như ở thung lũng, chỉ khác là bây giờ đo bằng bậc sáng.

| Số mảnh | Bao nhiêu số | So với cả bảng | Thời gian gửi | Độ lệch điển hình |
|---|---|---|---|---|
| 1 | 281 | 1,5% | 2 phút 21 giây | 29,4 |
| 5 | 1405 | 7,3% | 11 phút 43 giây | 17,9 |
| 10 | 2810 | 14,6% | 23 phút 25 giây | 11,6 |
| 20 | 5620 | 29,3% | 46 phút 50 giây | 7,8 |
| đủ 120 | $33\,720$ | 175,6% | 4 giờ 41 phút | 0 |

Nửa giờ thì vừa cho mười mảnh. Dòng cuối ghi ra để nhắc nhau. Gửi đủ mọi mảnh thì tấm ảnh lại đúng hoàn toàn, nhưng tốn hơn cả gửi thẳng, và cứ từ $69$ mảnh trở lên là đã tốn hơn rồi. Cách này chỉ có lợi khi ta bằng lòng với một số ít mảnh.

::: {.verse}
**Bên bàn điện báo**

| Dải ngang, dải dọc nhân nhau,
| Ban đầu chỉ thấy một màu nhá nhem.
| Thêm vài dải nữa mà xem,
| Có nhà, có cửa, lại kèm hải đăng.
| Dây diều chẳng dọc chẳng ngang,
| Cuối hàng đứng đợi, muộn màng mới lên.
:::

## Vì sao ít mảnh mà đủ

Muốn đúng từng điểm ảnh thì phải có $120$ mảnh, vậy sao chỉ mười mảnh đã xem được? Vì một tấm ảnh hay lặp lại chính mình. Hãy nhìn một hàng bất kỳ rồi nhìn hàng ngay bên dưới. Hai hàng gần như giống hệt nhau. Trên trời chúng chỉ khác nhau chút xíu, còn bức tường thì từ trên xuống dưới vẫn là bức tường. Nếu hai hàng bằng nhau hoàn toàn thì hàng thứ hai không cần thêm mảnh nào, còn nếu chỉ gần bằng nhau thì thêm một mảnh nhẹ là đủ. Vì thế trọng số giảm rất nhanh. Nếu rút mỗi dải về độ dài $1$ như một mũi tên thì trọng số chính là giá trị kỳ dị của bảng. Ở tấm ảnh này, ba trọng số đầu là $24\,439$, $2076$, $1707$, đến mảnh thứ mười chỉ còn $605$.

Không phải ảnh nào cũng được như vậy. Sáng hôm ấy cô Eleanor trượt chân ngoài bãi biển và bấm nhầm một tấm toàn cát, mà trong cát thì mỗi hạt sáng một kiểu. Hàng trên chẳng cho biết gì về hàng dưới. Mảnh thứ nhất cho màu xám trung bình, còn sau đó trọng số gần như không giảm: $17\,652$, $1714$, $1666$, đến mảnh thứ mười vẫn còn $1483$.

![Hình 4. Thị trấn và bãi cát, mỗi bên mười mảnh. Các thanh là trọng số của mảnh 2 đến mảnh 20, thanh màu cam là những mảnh được gửi đi.](figs/04-vi.svg)

| Số mảnh | Độ lệch điển hình, thị trấn | Độ lệch điển hình, bãi cát |
|---|---|---|
| 1 | 29,4 | 73,4 |
| 10 | 11,6 | 64,8 |
| 20 | 7,8 | 56,3 |

Một trang toàn ngẫu nhiên thì không gói vào vài dải số được. Đừng trách phương pháp. Trong cát chẳng có điều gì để nói cho gọn hơn cả.

## Đám cháy hóa ra là con diều

Năm giờ kém năm, gửi xong. Sáu giờ, câu trả lời theo dây điện quay về, cả phòng điện báo xúm lại đọc.

THỊ TRẤN RẤT ĐẸP. HẢI ĐĂNG RẤT ĐẸP. CÁI GÌ CHÁY SAU NGÔI NHÀ THỨ HAI.

Hãy xem lại tấm mười mảnh ở Hình 3. Phía trên ngôi nhà thứ hai từ trái sang có một đám mây xám lơ lửng. Đó là con diều. Còn sợi dây diều, vốn chạy chéo qua tấm ảnh xuống tận tay Oliver, thì hầu như chẳng thấy đâu. Tờ báo lớn đã xếp chữ xong cả hàng tít. Trong ảnh cũng có Oliver, đứng một mình giữa đồng cỏ, một tay chìa ra, và người ta tưởng đó là cậu bé đã báo cháy.

Sao lại đúng là sợi dây? Alice đem thử với những hình vuông nhỏ, mỗi hình tám hàng tám cột.

![Hình 5. Ba đường kẻ và số mảnh cần cho mỗi đường.](figs/05-vi.svg)

Đường nằm ngang chỉ là một mảnh. Dải bên trái cho biết đường kẻ ở hàng nào, dải phía trên cho biết từ cột nào đến cột nào. Đường thẳng đứng cũng là một mảnh. Nhưng với đường chéo, mỗi hàng tối ở một chỗ khác nhau. Không hàng nào là bản sáng hơn hay tối hơn của hàng khác, cho nên tám hàng cần đủ tám mảnh. Tám mảnh ấy lại nặng bằng nhau, chẳng ai nói được nên gửi mảnh nào trước. Con diều cũng toàn cạnh chéo. Trong tấm ảnh, những thứ này vừa mảnh vừa nhỏ, chẳng nặng bao nhiêu, nên phải đứng tít cuối hàng. Sợi dây chiếm chưa đến một phần trăm số điểm ảnh.

Cách đo không sai. Nó coi mọi điểm ảnh như nhau rồi cộng các bình phương, và tính như thế thì tấm ảnh nhận được là tốt. Nhưng con mắt đâu có đếm điểm ảnh. Mắt nhìn theo cánh tay cậu bé, tự hỏi cậu đang cầm gì, rồi thấy một đám cháy.

"Gửi tiếp mười mảnh nữa đi," cô Eleanor nói.

Gửi được ngay, vì đường sắt đã dùng xong đường dây. Những gì gửi lúc trước không bỏ phí, mảnh mới cứ việc cộng thêm vào mảnh cũ. Lại mất hai mươi ba phút hai mươi lăm giây nữa. Trong lúc chờ, Alice ngồi đếm trên tấm ảnh gốc rồi tự tay viết thêm một dòng vào mẫu điện: *kẻ một sợi dây sẫm màu từ hàng 15, cột 46 đến hàng 97, cột 104*. Trong đó có bốn con số. Anh điện báo viên gửi chúng hết hai giây.

![Hình 6. Con diều và đoạn đầu sợi dây sau 10, 20 và 40 mảnh, cuối cùng là trong ảnh gốc.](figs/06-vi.svg)

Vậy đường chéo chỉ tốn kém khi ta nói bằng hàng và cột. Nói bằng cách khác thì chỉ tốn bốn con số.

## Trắng hơn cả trắng

Bên kia núi còn hỏi thêm một câu. Theo năm mảnh đầu tiên, ngọn hải đăng phải sáng tới $291$, mà thang độ sáng ở chỗ họ chỉ đến $255$.

Chẳng ai tính nhầm cả. Các mảnh không biết gì về cái thang ấy. Chúng được cộng dồn, mảnh này sáng quá, mảnh sau lại làm tối bớt, và khi còn thiếu mảnh thì tổng có thể vượt ra ngoài, ở đầu trên hoặc đầu dưới. Ta chỉ việc cắt đi. Số nào trên $255$ thì ghi $255$, số nào dưới $0$ thì ghi $0$. Ảnh thật không có số nào nằm ngoài thang, nên cắt như thế chỉ có gần đúng hơn chứ không xa thêm.

Họ còn muốn có ảnh màu. Một tấm ảnh màu là ba bảng số cùng cỡ, một bảng cho màu đỏ, một bảng cho màu lục, một bảng cho màu lam, bảng nào gửi riêng bảng nấy. Vậy là tốn gấp ba, mỗi bảng mười mảnh thì hết $8430$ số. Không nhất thiết phải lấy số mảnh bằng nhau cho cả ba bảng. Ba bảng của thị trấn này khá giống nhau, nhưng chỉ ở bảng đỏ thì mái nhà mới sáng lên.

![Hình 7. Hai ngôi nhà có màu và ba bảng số làm nên chúng. Ở bảng đỏ, mái nhà sáng.](figs/07-vi.svg)

## Đây có phải cách tốt nhất không?

Tấm ảnh của chúng ta còn nhỏ. Ảnh lớn có một nghìn hàng, một nghìn cột, tức là một triệu con số. Muốn gửi hết, anh điện báo viên phải ngồi gõ hơn năm ngày năm đêm. Ở cỡ này, một mảnh tốn $1000+1000+1=2001$ số.

| Số mảnh | Bao nhiêu số | So với một triệu |
|---|---|---|
| 10 | $20\,010$ | 2,00% |
| 20 | $40\,020$ | 4,00% |
| 50 | $100\,050$ | 10,01% |
| 100 | $200\,100$ | 20,01% |
| 500 | $1\,000\,500$ | 100,05% |

Cùng số mảnh ấy, ở ảnh lớn lại chiếm phần nhỏ hơn so với ảnh nhỏ, vì bảng số lớn lên theo cả hai chiều, còn mỗi dải chỉ dài ra theo một chiều.

Oliver đề nghị đi đăng ký phát minh. Đã chứng minh rồi còn gì, không ai làm tốt hơn được nữa. Giáo sư bảo cậu đọc lại phép chứng minh, lần này đọc thật chậm. Ở đó chỉ nói rằng trong các tổng có nhiều nhất mười mảnh, không tổng nào gần bảng số hơn, nếu ta đo độ lệch bằng lực kéo lớn nhất hoặc bằng các bình phương. Còn những cách không dùng dải số thì phép chứng minh không nhắc đến.

Thật ra phần lớn máy ảnh dùng một cách khác, gọi là JPEG. Cách này cắt ảnh thành những ô vuông nhỏ, mỗi ô tám hàng tám cột. Cứ mỗi ô mà đi tìm dải số tốt nhất thì ba mảnh đã tốn $51$ số, bốn mảnh tốn $68$ số, nhiều hơn cả $64$ điểm ảnh. Vì vậy JPEG chẳng tìm gì hết. Cách này có sẵn $64$ mẫu sóng cố định, dùng chung cho mọi tấm ảnh trên đời, và chỉ gửi đi mỗi mẫu có mặt bao nhiêu trong ô ấy. Các mẫu thì không phải gửi, vì bên nhận đã cất sẵn trong ngăn kéo từ lâu. Nhiều con số nhỏ đến mức bỏ đi cũng được.

![Hình 8. Bốn trong 64 mẫu cố định. Mỗi ô của tấm ảnh được ghép từ các mẫu này, mẫu nào cũng có trọng số riêng.](figs/08-vi.svg)

Phân tích giá trị kỳ dị thì giống như ông thợ may, đo riêng cho một bảng số này rồi mới cắt dải, nên phải gửi cả dải số đi cùng. Cách ấy đáng công ở những nơi chẳng ai có sẵn ngăn kéo mẫu: bảng số về hoa, về khách hàng, về thời tiết, về từ ngữ.

## Con đường đã đi

![Hình 9. Từ tấm ảnh đến bức điện.](figs/09-vi.svg)

Rốt cuộc tờ báo lớn cũng in tấm ảnh, có đủ diều và dây diều. Bên dưới có dòng chữ nhỏ cho biết không hề có đám cháy nào. Cô Eleanor cắt ra, treo trong nhà kho gạch đỏ, giữa mấy cỗ máy. Mèo Euclid ngắm rất lâu, nhất là chỗ mặt biển, nơi có thể đoán là có cá.

Anh điện báo viên cất giữ cả $5624$ con số, và khá tự hào về chúng. Anh chỉ còn muốn biết một điều. Anh không có máy ảnh, không có cỗ máy bằng đồng, cũng chẳng có ông giáo sư nào trong nhà. Nhưng anh có một cái bàn bếp, một cái kéo, và chủ nhật được nghỉ. Ở nhà có tự làm thử những chuyện này được không?

## Bí mật toán học

> Một ảnh không màu là một ma trận $A$ có $m$ hàng, $n$ cột, các phần tử nằm từ $0$ đến $255$. Với $A=U\Sigma V^{\mathsf T}$, ảnh ghép từ $k$ mảnh là
>
> $$A_k=\sigma_1\mathbf u_1\mathbf v_1^{\mathsf T}+\dots+\sigma_k\mathbf u_k\mathbf v_k^{\mathsf T}$$
>
> **Số con số phải gửi:** $k(m+n+1)$ thay cho $mn$. Chỉ có lợi khi $k<\dfrac{mn}{m+n+1}$.
>
> **Độ lệch điển hình của một điểm ảnh:** $\sqrt{\dfrac{\sigma_{k+1}^2+\dots+\sigma_r^2}{mn}}$.
>
> **Trong mọi ma trận có hạng không quá $k$,** không ma trận nào có độ lệch điển hình nhỏ hơn.
>
> **Sau cùng,** phần tử nào dưới $0$ thì ghi $0$, phần tử nào trên $255$ thì ghi $255$.

Dải $\mathbf u_1$ đứng ở mép trái, dải $\mathbf v_1^{\mathsf T}$ nằm ở mép trên, còn $\sigma_1$ là trọng số. Cả hai dải được chia tỉ lệ sao cho khi xem là mũi tên thì chúng dài $1$. Số $r$ là hạng, tức là số mảnh có trọng số khác $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ảnh là bảng số | Ô cửa sổ làm bằng những con số nhỏ | Tính toán được với ảnh |
| Một mảnh | Một dải bên trái, một dải phía trên | Nói về mọi điểm ảnh bằng ít con số |
| Vì sao được | Một hàng và hàng ngay bên dưới | Biết trước ít mảnh có đủ không |
| Bãi cát | Mười mảnh vẫn là nồi cháo xám | Nhận ra thứ không gói gọn được |
| Đường chéo | Tám hàng, tám mảnh | Biết cái gì đến sau cùng |
| Gửi thêm sau | Đám mây thành con diều | Làm ảnh rõ hơn mà không phải gửi lại |
| Mẫu cố định | Ngăn kéo của bên nhận | Biết khi nào nên dùng cách khác |

## Thử nghĩ xem

1. Một tấm ảnh có $200$ hàng và $300$ cột. Mười mảnh cần bao nhiêu con số, bằng mấy phần của cả ảnh?
2. Có người chụp một tấm khăn trải bàn toàn sọc thẳng đứng. Cần mấy mảnh để có ảnh đúng hoàn toàn? Nếu cầm máy nghiêng đi thì sao?
3. Sau năm mảnh, một điểm ảnh có giá trị $-12$. Giá trị thật của nó nằm từ $0$ đến $255$. Vì sao ghi $0$ vào đó thì chắc chắn ảnh gần đúng hơn?

::: {.answers}
**Lời giải.** 1. $10\cdot(200+300+1)=5010$ trong số $60\,000$ con số, khoảng $8{,}4$ phần trăm. 2. Một mảnh là đủ, vì mọi hàng đều bằng nhau. Cầm máy nghiêng thì trong ảnh các sọc chạy chéo, các hàng không còn giống nhau nữa, và phải cần nhiều mảnh, dù tấm khăn vẫn là tấm khăn ấy. 3. Giá trị thật là $0$ hoặc lớn hơn. Vậy số $0$ nằm giữa $-12$ và giá trị thật, hoặc chính là giá trị thật, nên $0$ gần hơn.
:::

## Ghi chú lịch sử

**Tô màu theo số.** Ngày 28 tháng 11 năm 1964, tàu thăm dò Mariner 4 lên đường, đi $228$ ngày thì đến sao Hỏa. Tấm ảnh đầu tiên về đến Phòng thí nghiệm Sức đẩy Phản lực ở California dưới dạng những con số. Nhân viên bộ phận viễn thông nóng ruột, không chờ được đến lúc các con số được xử lý thành ảnh. Một cái máy in chúng ra những dải giấy, họ gắn các dải cạnh nhau lên một tấm bảng rồi tô tay, như trong trò tô màu theo số. Hình ảnh truyền hình đầu tiên về sao Hỏa mà người ta được ngắm là một bảng số tô bằng tay. Nó được đóng khung và tặng cho William H. Pickering, giám đốc phòng thí nghiệm.

*Nguồn: NASA Photojournal, PIA14033, "First TV Image of Mars (Hand Colored)".*

**Một giáo sư gồm mười hai mảnh.** Thuật toán hiệu quả đầu tiên để tính các giá trị kỳ dị do Gene Golub và William Kahan công bố năm 1965. Năm 2006, Cleve Moler viết về chuyện ấy và cảm ơn Golub bằng một tấm ảnh. Ông lấy một tấm ảnh màu chụp Golub, $897$ hàng và $598$ cột, xếp ba bảng đỏ, lục, lam chồng lên nhau thành một bảng $2691$ hàng, rồi cho xem tổng của $12$, $50$ và $120$ mảnh trong số $598$ mảnh. Với mười hai mảnh, theo ông, đã nhận ra được Gene, nhất là khi ta nheo mắt. Với năm mươi mảnh thì bắt đầu đọc được công thức trên tấm bảng sau lưng.

*Nguồn: C. Moler, "Professor SVD", MathWorks, 2006.*
