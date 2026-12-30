---
title: Một ngày vắng bác Edmund
form: 2
quote: "Tôi đi bằng dao, về bằng thìa với nĩa. Đi thế mới biết hết cái bàn."
by: "Hạt đậu, vừa đi dạo về"
---

Tìm kính suốt ba ngày không thấy, bác Edmund kết luận rằng cặp kính không lạc mà đã bỏ bác đi hẳn, và bác đáp chuyến tàu sớm lên tỉnh mua cặp khác. Chìa khóa cửa hàng bác giao tận tay Alice. Oliver thì được một mẩu giấy, trong đó dặn rằng thứ gì cũng được sờ vào, trừ chiếc mũ cao treo cạnh tấm bảng, vì chiếc mũ ấy bác thắng cược đàng hoàng mới có.

Thế là trọn một ngày, cửa hàng thuộc về hai bạn ấy, và về cả bạn nữa. Có ba thí nghiệm để thử và chín câu đố khách để quên trên quầy. Vài câu cần đến bút chì, còn có một thí nghiệm cần một hạt đậu.

## Phòng thí nghiệm

### Tấm bảng trên tường

Trên bảng treo ba chiếc chìa cũ. Năm người khách sắp đến, mỗi người mang một chiếc chìa mới. Nhận một chiếc mới thì được đổi đi một chiếc cũ, với điều kiện là đổi xong, chốt đồng vẫn đến được mọi chỗ. Liệu bạn có treo được ba chiếc mới lên bảng không? Hãy đoán trước, rồi mới xem hệ số. Sẽ có hai người khách đành mang chìa về. Thử nghĩ xem vì sao lại đúng hai người ấy.

::: {.play #swap-board}
![Hình 1. Tấm bảng, cái lệ và chiếc chìa mới đầu tiên. Đổi chiếc nào trong ba chiếc cũ thì được?](figs/01-vi.svg)

Không có màn hình thì chơi bằng giấy. Mỗi chiếc chìa là một mẩu giấy ghi ba con số. Xếp $(1,0,0)$, $(0,1,0)$, $(0,0,1)$ thành một hàng. Khách lần lượt mang đến $(0,2,1)$, $(1,1,1)$, $(1,3,2)$, $(1,0,1)$ và $(5,-3,8)$. Mỗi lần, hãy viết công thức của chiếc mới, ghép từ các mẩu đang nằm trong hàng lúc ấy. Mẩu cũ nào có hệ số khác $0$ thì đổi đi được.
:::

Chìa của người thứ ba là tổng của hai chiếc mới đầu tiên. Công thức chỉ dùng chìa mới, chiếc cũ còn lại có hệ số $0$, nên không có gì để đổi. Người thứ năm đến khi trên bảng đã treo ba chiếc mới. Ba chiếc ấy sinh ra cả không gian, nên chìa của ông ghép được từ chúng, và bất cứ chiếc nào khác mang ba con số cũng vậy. Ở đây không thể có quá ba chiếc chìa độc lập. Dưới đây là một cách chơi. Chìa mới treo lên bảng rồi thì gọi là $\mathbf w_1$, $\mathbf w_2$, $\mathbf w_3$. Ai đổi những chiếc cũ khác thì gặp những hệ số khác.

| Chìa mới | Công thức từ các chìa trên bảng | Chiếc đổi đi |
|---|---|---|
| $(0,2,1)$ | $2(0,1,0)+(0,0,1)$ | $(0,1,0)$ |
| $(1,1,1)$ | $(1,0,0)+\frac12\mathbf w_1+\frac12(0,0,1)$ | $(0,0,1)$ |
| $(1,3,2)$ | $\mathbf w_1+\mathbf w_2$ | không có, khách mang về |
| $(1,0,1)$ | $-(1,0,0)-\mathbf w_1+2\mathbf w_2$ | $(1,0,0)$ |
| $(5,-3,8)$ | $3\mathbf w_1-9\mathbf w_2+14\mathbf w_3$ | không có, khách mang về |

### Hạt đậu đi dạo

Bạn cần một cái bàn, một con dao, một chiếc nĩa, một chiếc thìa và một hạt đậu khô. Đặt ba món lên bàn sao cho không có hai món nào cùng phương. Từ lúc này được đẩy chúng đi chỗ khác, nhưng không được xoay. Hạt đậu đi dọc theo con dao một đoạn, rồi dọc theo chiếc thìa, rồi dọc theo chiếc nĩa. Đoạn nào cũng dài ngắn tùy ý, đi xuôi hay đi lùi đều được.

Cho hạt đậu đi hết chiều dài con dao, đến tận mũi dao. Từ đó chỉ đi theo thìa và nĩa thì có về được chỗ xuất phát không?

Được, và lần nào cũng được. Đẩy chiếc thìa cho đường thẳng của nó đi qua hạt đậu, đẩy chiếc nĩa cho đường thẳng của nó đi qua chỗ xuất phát. Món nào ngắn quá thì lấy ngón tay kẻ tiếp. Hai đường thẳng ấy không song song nên phải cắt nhau ở một chỗ. Hạt đậu đi theo thìa đến chỗ cắt, rồi theo nĩa về nhà. Đó là một chuyến đi vòng, trong đó không phải món nào cũng đứng yên. Vậy ba mũi tên như thế trên mặt bàn là phụ thuộc. Còn nếu có hai món cùng phương thì riêng hai món ấy đã đủ làm một chuyến đi vòng, chẳng cần món thứ ba.

![Hình 2. Bên trái: hạt đậu đi hết con dao, đi hết chiếc thìa, rồi đi lùi theo chiếc nĩa là về đến nhà. Bên phải: hạt đậu đi hết con dao rồi leo lên theo chiếc thìa, dao và nĩa không đưa xuống được.](figs/02-vi.svg)

Bây giờ cất chiếc thìa đi, chỉ dùng dao và nĩa. Hạt đậu vừa rời chỗ xuất phát theo con dao là hết đường về, vì đường thẳng theo phương chiếc nĩa kẻ qua hạt đậu không đi qua chỗ xuất phát. Hai mũi tên khác phương thì độc lập.

Cuối cùng, đặt cán thìa ở mũi dao và gác đầu kia lên một quyển sách. Hạt đậu đi hết con dao rồi leo lên theo chiếc thìa. Dao và nĩa chỉ đưa hạt đậu qua lại ở nguyên độ cao ấy, không về nhà được, vậy ba món bây giờ độc lập. Thêm một chiếc bút chì, đặt theo hướng nào tùy bạn, thì lại có chuyến đi vòng. Trong không gian ba chiều, bốn mũi tên bao giờ cũng phụ thuộc.

### Bức tranh qua điện thoại

Vẽ một hình vuông chia thành ba hàng, mỗi hàng ba ô, và viết vào mỗi ô một con số. Đó là một bức tranh trên chín ngọn đèn của bác Edmund, con số cho biết đèn sáng bao nhiêu. Ở đây số nào cũng được, kể cả số âm, vì nếu cấm số âm thì các bức tranh không còn làm thành một không gian. Ở đầu dây bên kia, một người bạn phải vẽ lại đúng bức ấy. Bạn phải đọc chín con số.

Bây giờ hai người hẹn trước rằng cột trái luôn giống hệt cột phải. Còn phải đọc mấy con số? Đoán đã, rồi thử.

| Lời hẹn | Phải đọc mấy số | Những ô nào |
|---|---:|---|
| Không hẹn gì | $9$ | Tất cả |
| Trái giống phải | $6$ | Cột trái và cột giữa |
| Trên giống dưới | $6$ | Hàng trên và hàng giữa |
| Cả hai | $4$ | Một góc, ô giữa cạnh trái, ô giữa cạnh trên, ô chính giữa |

Ta vừa đếm những số được tự do chọn, vậy các con số ấy chính là số chiều. Lấy một bức trái giống phải cộng với một bức trên giống dưới, ô nào cộng với ô nấy. Số chiều của hai loại là $6$ và $6$, cộng lại quá $9$, nên dễ tưởng rằng bức nào cũng viết được thành một tổng như thế. Nhưng bốn con số ở dòng cuối nằm trong cả hai loại, và công thức cho hai không gian nói rằng $6+6-4=8$. Còn thiếu một chiều.

![Hình 3. Một bức có hai bên bằng nhau, một bức có trên dưới bằng nhau, và tổng của chúng. Cộng hai góc đối nhau, trừ hai góc kia, lần nào cũng được 0.](figs/03-vi.svg)

Có một phép thử tìm ra những bức không viết được thành tổng như thế. Trong Hình 3, góc trên bên trái và góc dưới bên phải tô màu cam, hai góc kia màu lam. Cộng số ở hai góc cam rồi trừ đi số ở hai góc lam. Nếu trái giống phải, mỗi góc cam có một góc lam cùng hàng mang đúng con số ấy, nên kết quả là $0$. Nếu trên giống dưới, mỗi góc cam có một góc lam cùng cột mang đúng con số ấy, và kết quả cũng là $0$. Vậy tổng nào cũng cho $0$. Bây giờ chỉ thắp một ngọn đèn duy nhất, ở một góc cam. Phép thử cho $1$, và ta biết ngay không có hai bức nào thuộc hai loại ấy cộng lại thành nó, dù chưa thử cặp nào.

Chiều ngược lại cũng đúng. Những bức qua được phép thử có $8$ số được tự do chọn, vì biết ba góc là biết góc thứ tư. Các tổng nằm trong số đó và cũng có số chiều $8$, mà không gian con có đủ số chiều thì chính là tất cả. Vậy bức nào qua được phép thử cũng viết được thành tổng.

## Câu đố

1. Trong hộp có bốn chiếc chìa: $(1,0,0)$, $(0,1,0)$, $(1,1,0)$ và $(0,0,1)$. Bạn muốn để một chiếc ở nhà mà vẫn đến được mọi chỗ. Chiếc ấy có thể là chiếc nào?
2. Một người khách khoe rằng ông có hai cơ sở của cùng một mặt phẳng, một cơ sở hai vector và một cơ sở tốt hơn, có những ba. Bạn nói gì với ông?
3. Hai chiếc chìa $(1,2,0)$ và $(2,4,1)$ độc lập. Trong ba chiếc $(1,0,0)$, $(0,1,0)$, $(0,0,1)$, thêm chiếc nào thì được một cơ sở của không gian?
4. Trên một tấm bản đồ, hai con phố chạy theo $(1,1)$ và $(1,-1)$. Chỗ $(5,1)$ có địa chỉ nào? Nếu gọi hai con phố theo thứ tự ngược lại thì sao?
5. Xét các bảng số hai hàng ba cột, hàng nào cũng có tổng bằng $0$. Không gian các bảng ấy có số chiều bao nhiêu?
6. Tìm một cơ sở của không gian các đa thức $a+bx+cx^2$ có giá trị $0$ tại $x=1$.
7. Một cỗ máy có một trăm cần gạt và ba mặt đồng hồ. Có ít nhất bao nhiêu cách gạt độc lập mà không chiếc kim nào nhúc nhích?
8. Bảng số của một cỗ máy có các hàng $(1,0,1,2)$, $(0,1,1,3)$ và $(1,1,2,5)$. Bốn không gian của nó có số chiều bao nhiêu? Số chỉ nào của máy cũng qua được một phép thử, đó là phép thử nào?
9. Hai không gian $5$ chiều nằm trong một không gian $8$ chiều. Có thể nào phần chung của chúng chỉ là vector $\mathbf 0$?

::: {.answers}
**Lời giải.**

1. Một chiếc bất kỳ trong ba chiếc đầu, vì mỗi chiếc là tổng hoặc hiệu của hai chiếc kia. Chỉ để lại được một chiếc, không phải hai. Chiếc $(0,0,1)$ phải mang theo, vì chỉ có nó đi lên cao.
2. Một trong hai bộ không phải là cơ sở. Mọi cơ sở của một không gian có số vector bằng nhau, mà trong mặt phẳng thì ba vector luôn phụ thuộc.
3. $(1,0,0)$ hoặc $(0,1,0)$. Chiếc $(0,0,1)$ không giúp gì. Lấy chìa thứ hai bớt đi hai vòng chìa thứ nhất là ra nó, vậy hai chiếc đã có làm thay được nó rồi.
4. $(3,2)$, vì $3(1,1)+2(1,-1)=(5,1)$. Theo thứ tự ngược lại thì là $(2,3)$. Địa chỉ mà không nói thứ tự hai con phố thì không ai tìm ra nhà.
5. $4$. Mỗi hàng có hai số được tự do chọn, số thứ ba theo đó mà ra.
6. Chẳng hạn $x-1$ và $x^2-1$. Điều kiện là $a+b+c=0$, nên $b$ và $c$ được tự do chọn, còn $a=-b-c$. Số chiều là $2$.
7. Ít nhất $97$. Ma trận có ba hàng nên hạng nhiều nhất là $3$, mà số chiều của không gian nghiệm bằng $100$ trừ đi hạng.
8. Hàng thứ ba là tổng của hai hàng đầu, nên hạng là $2$. Không gian cột $2$, không gian nghiệm $4-2=2$, không gian hàng $2$, không gian nghiệm trái $3-2=1$. Phép thử là: số ở mặt đồng hồ thứ nhất cộng số ở mặt thứ hai bằng số ở mặt thứ ba.
9. Không. Phần chung của chúng có số chiều ít nhất là $5+5-8=2$.
:::

## Sổ tay của cả chương

| Truyện | Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|---|
| 5.1 | Độc lập tuyến tính | Chỉ khi không vặn chìa nào, chốt mới ở nhà | Biết rằng không có gì thừa |
| 5.2 | Phép thay thế | Chìa mới thế chỗ một chiếc cũ có phần trong nó | Bộ độc lập không bao giờ dài hơn hệ sinh |
| 5.3 | Cơ sở | Chiếc hộp không thiếu chìa nào, không thừa chìa nào | Mỗi chỗ có đúng một công thức |
| 5.4 | Số chiều | Bảng giá, mỗi vũ trụ một giá | So sánh các không gian bằng cách đếm những số được tự do chọn |
| 5.5 | Tọa độ | Một ngôi nhà, hai địa chỉ | Đổi chỗ thành số, rồi đổi số thành chỗ |
| 5.6 | Bốn không gian con và hạng | Hai căn phòng phía cần gạt, hai căn phòng phía đồng hồ | Biết một bảng số cho ra được gì, bỏ qua gì và không bao giờ cho ra gì |
| 5.7 | Tổng và giao | Con đường thuộc về cả hai nước | Đếm chung hai không gian có phần trùng nhau |

::: {.verse}
**Lời nhắn để trên quầy**

| Chìa nào chiếc khác làm thay
| Cứ cho nằm ngủ cả ngày trên giường.
| Chiếc nào đi mở thêm đường
| Phải mang theo, kẻo lỡ phương trời xa.
| Hộp nào vừa đủ, đếm ra
| Cũng ngần ấy chiếc, dẫu là hộp ai.
| Ghi vòng đúng chỗ, chớ sai:
| Mỗi nơi một bộ, không hai bao giờ.
| Đổi chìa, số khác bất ngờ,
| Ngôi nhà vẫn cứ trơ trơ chỗ này.
| Đường chung hai nước qua đây,
| Tính tiền một lượt, đừng bày thành hai.
:::

## Cánh cửa tiếp theo

Dọn dẹp xong xuôi thì không thấy hạt đậu đâu. Lần cuối cùng Oliver nhìn thấy, nó đang lăn về phía chiếc tủ to nhất, và trông không có vẻ gì là định quay về. Cậu nằm sấp xuống, áp tai vào sàn. Hạt đậu chẳng thấy, chỉ thấy gió lùa ra từ gầm tủ, và trong gió có tiếng ù ù.

Chiếc tủ đứng sát bức tường ấy đã ba mươi năm, bác Edmund chưa xê dịch lần nào. Mai bác về, mang theo cặp kính mới, và thể nào bác cũng muốn biết cái gì kêu ù ù. Trên đời có những cánh cổng làm biến đổi mọi thứ đi qua. Giả sử ta đã rình bên một cánh cổng như thế, nhưng mới chỉ thấy nó làm gì với mấy chiếc chìa của một cơ sở. Vậy có đoán được nó làm gì với mọi thứ còn lại không?
