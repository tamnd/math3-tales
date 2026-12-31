---
title: Xưởng thí nghiệm trên toa ăn
form: 2
quote: "Xin đừng gõ lên bàn của tôi. Bát súp cứ sóng sánh theo nhịp đấy."
by: "Bác đầu bếp toa ăn, nói với một vị khách cầm đôi dùi"
---

Tàu đã ra khỏi thung lũng, và trên toa ăn chẳng có việc gì làm cho đến bữa trưa. Trên bàn có sáu tấm thẻ úp mặt, ba mẩu giấy trắng, một chiếc khăn giấy kẻ ô vuông và một bát đậu khô mà đến trưa bác đầu bếp mới cần đến. Người đánh trống đang rảnh, Euclid đã chiếm chỗ cạnh cửa sổ, và ai đi ngang qua cũng có thể ngồi xuống thử các trò này.

## Phòng thí nghiệm

### 1. Sáu tấm thẻ úp

Người đánh trống đã nghĩ ra sáu điệu trống. Một điệu trống không có điểm cuối, nên mỗi tấm thẻ chỉ ghi sáu nhịp đầu, từ nhịp 0 đến nhịp 5, mỗi nhịp là gõ hoặc nghỉ. Thẻ nào cũng che kín. Bạn có thể mở từng nhịp một. Sau đó bạn tự làm một điệu không có trên tấm thẻ nào.

::: {.play #missing-drum}
![](figs/01-vi.svg)

**Phải mở ít nhất bao nhiêu nhịp để biết chắc điệu của bạn không có trên tấm thẻ nào?** Hãy nói to một con số. Rồi mở các nhịp, đặt sáu nhịp của bạn ở hàng dưới cùng, và lật hết mọi tấm thẻ.

Trên giấy thì làm như sau. Một người bạn viết sáu hàng, mỗi hàng sáu ký hiệu, 1 là gõ và 0 là nghỉ, rồi lấy đồng xu che từng ký hiệu. Bạn nhấc càng ít đồng xu càng tốt, viết ra hàng của mình, rồi nhấc hết các đồng xu còn lại. Hãy chơi ba lần, vì một lần thì có thể chỉ là may mắn.
:::

Kết quả là thế này. Hãy đoán xong rồi mới đọc. Sáu tấm thẻ đầu tiên của người đánh trống như sau.

| Thẻ | Nhịp 0 đến 5 | Nhịp mang số của tấm thẻ | Làm ngược lại |
|---|---|---:|---:|
| 0 | 1 0 1 1 0 1 | 1 | 0 |
| 1 | 1 1 0 0 1 0 | 1 | 0 |
| 2 | 0 1 1 0 1 1 | 1 | 0 |
| 3 | 0 0 1 0 0 1 | 0 | 1 |
| 4 | 1 0 0 1 1 1 | 1 | 0 |
| 5 | 0 1 0 1 0 0 | 0 | 1 |

Sáu nhịp là đủ, mỗi tấm thẻ một nhịp, mỗi nhịp ở một chỗ khác nhau. Cột cuối đọc từ trên xuống chính là điệu mới 0 0 0 1 0 1, và nó khác từng tấm thẻ ở đúng nhịp bạn đã xem.

| Những nhịp bạn mở | Có chắc không? | Vì sao |
|---|---|---|
| không mở nhịp nào | không | chỉ có 6 trong 64 hàng có thể có nằm trên thẻ, nên bạn thường gặp may, nhưng may mắn không phải là chứng minh |
| năm nhịp, ở đâu cũng vậy | không | ít nhất một tấm thẻ vẫn bị che kín, và biết đâu đó chính là điệu của bạn |
| sáu nhịp, đều là nhịp 0 | không phải lúc nào cũng chắc | nếu một thẻ gõ và một thẻ khác nghỉ thì nhịp 0 của bạn không thể khác cả hai |
| sáu nhịp, mỗi thẻ một nhịp, các nhịp đều khác nhau | có | ở mỗi nhịp ấy điệu của bạn làm ngược lại |

Vậy sáu tấm thẻ cần sáu lần xem. Một quyển sổ mà số tự nhiên nào cũng có một trang thì mỗi số cần một lần xem, và đó là đường chéo ở Truyện 10.5.

### 2. Dao, nĩa và thìa

Bạn cần một con dao, một cái nĩa, một cái thìa, một cái đĩa và vài mẩu giấy. Hãy đặt dưới mỗi món một mẩu giấy. Trên mỗi mẩu, bạn viết một vài từ trong các từ dao, nĩa, thìa, hoặc viết cả ba, hoặc để trống. Bây giờ đến quy tắc cho cái đĩa: một món được đặt lên đĩa nếu tên của nó *không* có trên mẩu giấy của chính nó.

Hãy nhìn ba mẩu giấy. Có mẩu nào ghi đúng những món nằm trên đĩa không? Nếu không, hãy sửa một mẩu: ghi lên đó những món đang nằm trên đĩa. Rồi xếp lại cái đĩa theo quy tắc. Sau bao nhiêu lần sửa thì có một mẩu giấy khớp với cái đĩa?

![Hình 1. Bước đầu của ví dụ. Tên con dao có trên mẩu giấy của nó, nên dao ở lại trên bàn. Nĩa và thìa được đặt lên đĩa.](figs/02-vi.svg)

| Bước | Dưới dao | Dưới nĩa | Dưới thìa | Trên đĩa |
|---:|---|---|---|---|
| 1 | dao, nĩa | thìa | để trống | nĩa, thìa |
| 2 | dao, nĩa | thìa | nĩa, thìa | nĩa |
| 3 | dao, nĩa | nĩa | nĩa, thìa | không có món nào |
| 4 | để trống | nĩa | nĩa, thìa | dao |

Không bao giờ khớp. Mỗi lần sửa, cái đĩa lại né sang bên. Giả sử mẩu giấy dưới cái nĩa ghi đúng những món nằm trên đĩa. Nếu nĩa nằm trên đĩa thì tên nó có trên mẩu giấy của nó, và theo quy tắc nó không được nằm trên đĩa. Nếu nĩa không nằm trên đĩa thì tên nó không có trên mẩu giấy của nó, và khi ấy nó phải nằm trên đĩa. Có $8\cdot8\cdot8=512$ cách ghi ba mẩu giấy, và một chương trình đã thử hết, nhưng lý do thì mỗi lần chỉ cần xét một mẩu giấy. Lý do ấy cũng đúng với một ngăn kéo có vô hạn món. Bạn vừa xếp Câu lạc bộ Mất Ngủ ở Truyện 10.6 lên một cái đĩa.

### 3. Hạt đậu trên khăn giấy

Hãy lấy một chiếc khăn giấy hay một tờ giấy kẻ ô vuông, và coi như nó kéo dài vô tận sang phải và xuống dưới. Các hàng và các cột mang số 0, 1, 2, ... Bây giờ hãy đặt các hạt đậu khô, đầu tiên là hạt 0, rồi hạt 1, và tiếp tục như vậy, mỗi ô một hạt. Phải đi theo thứ tự nào để ô nào rồi cũng có hạt đậu của mình? Một lối là lối của con mèo ở Truyện 10.3: hạt 0 ở góc, rồi hết hàng chéo này đến hàng chéo khác, lúc nào cũng từ góc trên bên phải xuống góc dưới bên trái. Một lối khác đi theo hình vuông: hạt 0 ở góc, rồi đi xuống theo cột kế tiếp cho đến hết phần đã có đậu, rồi đi theo hàng kế tiếp từ bên trái sang đến góc, và cứ thế. Sau mỗi vòng như vậy, các hạt đậu xếp kín một hình vuông lớn hơn. Lối thứ ba thì xếp cho hết hàng 0 đã. Hãy đoán xem hạt đậu nào sẽ nằm ở hàng 3, cột 3. Sau đó hãy đặt thử, rồi mới đọc tiếp.

| Hàng | Cột | Theo hàng chéo | Theo hình vuông | Hết hàng 0 đã |
|---:|---:|---:|---:|---|
| 0 | 3 | 6 | 9 | 3 |
| 3 | 0 | 9 | 12 | không bao giờ |
| 3 | 3 | 24 | 15 | không bao giờ |
| 9 | 9 | 180 | 99 | không bao giờ |

![Hình 2. Hai lối đi trên chiếc khăn. Bên trái, các hạt đậu đi theo những hàng chéo, hết hàng này đến hàng khác. Bên phải, chúng đi xuống một cột mới, rồi đi dọc một hàng mới. Mỗi nét đứt là một bước nhảy đến đầu đoạn kế tiếp.](figs/03-vi.svg)

Cả hai lối đi đều tới mọi ô, và chúng cho những con số khác nhau. Vậy số của hạt đậu cho ta biết về lối đi. Còn việc ô nào cũng có một số thì cho ta biết về chiếc khăn: các cặp số là đếm được. Lối đi thứ ba cũng dùng vô hạn hạt đậu mà không ra khỏi hàng đầu tiên. Một cách hỏng chưa có nghĩa là cách nào cũng hỏng.

## Câu đố

Những câu đầu để làm trong lúc chờ súp. Với hai câu cuối thì tàu có đến muộn cũng chẳng sao.

1. Khách sạn kín phòng, phòng nào trong các phòng 0, 1, 2, ... cũng có một vị khách. Có thêm năm vị khách mới. Hãy nêu một quy tắc chuyển phòng. Khách phòng 12 chuyển đi đâu?
2. Trong ngăn kéo tối có nhiều khăn đỏ, nhiều khăn xanh và nhiều khăn vàng. Phải lấy ra bao nhiêu chiếc để chắc chắn có hai chiếc cùng màu? Bao nhiêu chiếc để chắc chắn có ba chiếc cùng màu?
3. Nếu đi theo hàng chéo thì hạt đậu nào nằm ở hàng 2, cột 5? Hạt đậu 50 nằm ở hàng nào, cột nào?
4. Bốn tấm thẻ ghi các nhịp 1 0 0 1, rồi 0 1 1 0, rồi 1 1 0 0, rồi 0 0 1 1. Hãy dùng đường chéo kia, từ góc trên bên phải xuống góc dưới bên trái. Bạn được điệu nào, và vì sao nó không có trên tấm thẻ nào?
5. Trong các tập hợp điệu trống sau, tập hợp nào là đếm được? Các điệu có đúng một tiếng gõ. Các điệu có hữu hạn tiếng gõ. Các điệu trong đó không có hai tiếng gõ nào ở hai nhịp liền nhau.
6. Hai người đánh trống chơi cùng lúc, mỗi người một điệu riêng. Hãy chứng tỏ rằng số cặp điệu trống như thế cũng nhiều đúng bằng số điệu trống đơn lẻ.
7. Có người nói: "Tôi liệt kê các số nằm giữa 0 và 1. Đầu tiên là mọi số có một chữ số sau dấu phẩy, rồi mọi số có hai chữ số, rồi mọi số có ba chữ số, và tiếp tục như vậy. Số nào rồi cũng đến lượt, nên chúng là đếm được." Số nào không bao giờ đến lượt?
8. Đây là ba quy tắc. Có ít nhất hai vị khách. Không ai tự chào mình. Ai được chào thì chào lại. Có suy ra được rằng có người được chào không? Có suy ra được rằng không ai được chào không?

::: {.answers}
**Lời giải.**

1. Khách phòng $n$ sang phòng $n+5$. Khách phòng 12 sang phòng 17, và các phòng từ 0 đến 4 trống.
2. Bốn chiếc, vì ba chiếc có thể mang ba màu khác nhau. Muốn có ba chiếc cùng màu thì cần bảy, vì sáu chiếc có thể gồm mỗi màu hai chiếc.
3. Các hàng chéo trước hàng chéo có tổng $2+5=7$ chứa $1+2+\dots+7=28$ hạt đậu, từ hạt 0 đến hạt 27. Vậy hàng chéo này bắt đầu bằng hạt 28 ở hàng 0, và ở hàng 2 là hạt 30. Vì $1+2+\dots+9=45$, hạt 45 bắt đầu hàng chéo có tổng 9, và hạt 50 nằm ở hàng 5, cột 4.
4. Trên bốn tấm thẻ, đường chéo ấy đi qua nhịp 3 của thẻ đầu, nhịp 2 của thẻ thứ hai, nhịp 1 của thẻ thứ ba và nhịp 0 của thẻ thứ tư. Đó là 1, 1, 1 và 0. Làm ngược lại thì được 0, 0, 0 và 1. Xếp theo thứ tự nhịp 0 đến 3, điệu ấy là 1 0 0 0. Nó khác mỗi tấm thẻ ở một nhịp.
5. Hai tập hợp đầu là đếm được. Điệu có đúng một tiếng gõ thì chỉ cần biết số của nhịp ấy. Biết danh sách hữu hạn các tiếng gõ thì biết một điệu có hữu hạn tiếng gõ, mà các danh sách ấy là đếm được (Truyện 10.4). Tập hợp thứ ba là không đếm được. Hãy thêm một nhịp nghỉ sau mỗi nhịp của một điệu bất kỳ: khi ấy không có hai tiếng gõ nào liền nhau, và hai điệu khác nhau vẫn khác nhau. Nếu tập hợp thứ ba đếm được thì mọi điệu trống gộp lại cũng đếm được.
6. Đặt các nhịp của người thứ nhất vào nhịp 0, 2, 4, ... và các nhịp của người thứ hai vào nhịp 1, 3, 5, ... Từ hai điệu ta được một điệu, và điệu đơn lẻ nào cũng tách trở lại được thành hai. Đó là một phép ghép cặp.
7. Chẳng hạn $\frac13=0{,}333\dots$ Danh sách ấy chỉ gồm những số có hữu hạn chữ số sau dấu phẩy. Những số ấy đếm được thì đúng rồi, nhưng còn những số khác.
8. Cả hai đều không suy ra được. Thế giới A: hai vị khách không chào nhau. Thế giới B: hai vị khách chào nhau. Ở cả hai thế giới, ba quy tắc đều đúng.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| Khi nào hai tập hợp cùng lực lượng? | Khi các phần tử của chúng ghép cặp được, một với một | Một lần ghép còn thừa chưa chứng minh được là hai lực lượng khác nhau |
| Thế nào là hữu hạn? | Ghép cặp được với các số từ 1 đến $n$ | Chỉ với tập hợp hữu hạn, một phần không trọn vẹn mới luôn nhỏ hơn toàn bộ |
| Thế nào là đếm được? | Xếp được vào một danh sách, phần tử nào cũng có chỗ | Có lối đi mắc kẹt mãi ở hàng đầu tiên |
| Có phải mọi thứ đều đếm được? | Không. Đường chéo làm ra một điệu trống mà danh sách còn thiếu | Hãy hỏi thứ mới có thuộc về danh sách ấy không |
| Có lực lượng lớn nhất không? | Không. Tập hợp các câu lạc bộ của một tập hợp luôn có lực lượng lớn hơn chính tập hợp ấy | Vì vậy không có tập hợp của mọi thứ |
| So sánh thế nào khi không có phép ghép cặp? | Bằng hai đơn ánh, mỗi chiều một đơn ánh | Chỉ một chiều thì chưa đủ |
| Giữa lực lượng của các căn phòng và lực lượng của các điệu trống có lực lượng nào không? | Các quy tắc thông thường không quyết định được | Điều này đúng nếu các quy tắc không mâu thuẫn với nhau |
| Một chứng minh ngắn nói về mọi danh sách thế nào? | Nhờ một chữ cái cho danh sách và một quy tắc trên một dòng | Tiếng "được" chỉ thuộc về câu viết trên giấy |

::: {.verse}
**Sổ khách của khách sạn**

| Mỗi người dời một cửa thôi,
| Phòng 0 bỏ trống, đón người mới sang.
| Trăm nhà vô tận xếp hàng,
| Ai theo lối chéo cũng mang số mình.
|
| Riêng người đánh trống đinh ninh
| Sổ anh mọi điệu đều in đủ đầy.
| Từng trang, một nhịp đổi thay,
| Điệu ta vừa gõ, sổ này có không?
|
| Làm ra rồi, hãy hỏi lòng:
| Vật này có phải cùng dòng ấy chăng?
| Dẫu cho bò đẹp như trăng,
| Thiếu trong sổ ngựa, ai rằng sổ sai?
:::

## Cánh cửa tiếp theo

Đến trưa thì có súp, và những hạt đậu nằm trong đó. Người đánh trống gõ nhịp bằng hai cái thìa. Alice đếm: anh đã gõ năm tiếng. Rồi cô bé dừng lại, cái thìa còn giơ trong tay, vì vừa nảy ra một câu hỏi.

Trong chương này họ đã đếm khách, đếm phân số, đếm điệu trống, và lần nào các số 0, 1, 2, ... cũng có sẵn, như những cái đĩa trên bàn. Họ đã gắn chúng lên cửa phòng và lên trang sách. Họ đã chứng minh rằng những số ấy không có số cuối cùng, và rằng tập hợp của chúng có cỡ vô hạn nhỏ nhất. Nhưng chưa ai nói chúng *là* gì. Năm vị khách thì nhìn thấy được. Đã ai nhìn thấy một số 5 bao giờ chưa?

![Hình 3. Một cái bát rỗng, và bên cạnh là các con số. Hẳn phải có một số làm ra trước tiên.](figs/04-vi.svg)

Giáo sư Abel đẩy bát đựng đường sang phía họ. Bát rỗng, vì Oliver đã đến trước ông. Trong đó có mấy viên đường? Chẳng có viên nào, Oliver đáp. Tốt, giáo sư nói, vậy là ta có cái để bắt đầu. Bên ngoài, những ngọn đồi thấp dần, và cuối cùng chỉ còn một cánh đồng rộng, bằng phẳng và trơ trụi. Tàu chạy chậm lại. Ở nơi ấy, liệu có dựng được mọi con số từ một cái bát rỗng và một từ "kế tiếp" không? Và ai đã làm ra con số đầu tiên?
