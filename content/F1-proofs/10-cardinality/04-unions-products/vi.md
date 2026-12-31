---
title: Trăm hành lang không có cuối
form: 2
quote: "Ai nhặt được va li này xin trả về phòng 907, dù tối nay phòng 907 nằm ở đâu."
by: "Nhãn dán trên một chiếc va li ở tiền sảnh"
---

Sáng hôm sau, cà phê đã pha xong mà xe vẫn còn lăn bánh vào sân. Bác trực đêm đếm được chín mươi chín khách sạn. Khách sạn nào cũng có một hành lang với các phòng 0, 1, 2, 3, ..., khách sạn nào cũng đang kín phòng thì đóng cửa. Giờ toàn bộ khách của họ ngồi trên va li mà nhìn bác. Tính cả nhà của bác nữa là một trăm.

Một đám đông vô tận thì bác biết cách xử lý: khách trong nhà nhân đôi số phòng, khách mới vào các phòng lẻ. Bác cầm ống nói lên và bắt đầu. Xong khách sạn thứ tư, bà khách ở phòng 1 đã lần lượt ở các phòng 2, 4, 8 và 16. Bà hỏi còn phải dọn bao nhiêu lần nữa. Bác tính vào mặt sau tờ hóa đơn cà phê. Sau chín mươi chín khách sạn, bà sẽ ở phòng $2^{99}$, một con số có ba mươi chữ số, và đã xách va li chín mươi chín lần.

"Thế thì để mỗi người dọn đúng một lần thôi," Oliver nói.

Hiếm khi bác trực đêm đặt ống nói xuống để nghe ai.

## Hai chữ số cuối

Oliver đánh số các nhà, nhà của bác trực đêm là 0, nhà cuối là 99. Rồi cậu dặn mọi người cùng một quy tắc: viết số phòng cũ, sau đó viết thêm hai chữ số của nhà mình. Vị khách ở phòng 9 của nhà 7 viết 9, viết tiếp 07, và dọn vào phòng 907. Bà khách phòng 1 thuộc nhà 0, nên bà viết 1, viết tiếp 00, rồi sang phòng 100 và ở yên đó.

| Chỗ cũ | Phòng mới |
|---|---:|
| nhà 7, phòng 9 | 907 |
| nhà 7, phòng 42 | 4207 |
| nhà 30, phòng 2 | 230 |
| nhà 0, phòng 1 | 100 |
| nhà 99, phòng 0 | 99 |

Ở dòng cuối, vị khách viết 0 rồi viết tiếp 99. Thành ra 099, mà trên cửa thì không ghi các số 0 đứng đầu.

Có khi nào hai vị khách gặp nhau trước cùng một cửa? Ta đọc số cửa từ đuôi lên. Trên cửa 4207, hai chữ số cuối là 07, vậy khách từ nhà 7 sang. Phần đứng trước là 42, tức là phòng cũ. Cửa 7 thì đọc là 007, vậy trong đó là khách phòng 0 của nhà 7. Mỗi cửa chỉ ra đúng một chỗ cũ, nên không ai phải chung phòng. Chỗ cũ nào cũng cho một cửa, nên không ai bị bỏ quên. Khách ở phòng $n$ của nhà $k$ có phòng mới là $100n+k$.

![Hình 1. Số trên cửa được cắt làm hai. Phần đầu là phòng cũ, hai chữ số cuối là nhà.](figs/01-vi.svg)

::: {.verse}
**Hai chữ số cuối**

| Hai chữ cuối là nhà,
| Những chữ đầu là phòng.
| Nghìn vị đi tìm cửa,
| Đọc một lượt là xong.
|
| Phòng chín của nhà bảy,
| Chín trăm linh bảy thôi.
| Phòng hai, nhà ba chục,
| Hai trăm ba mươi, mời!
|
| Chẳng ai chen ai cả,
| Chẳng ai quên mất nhà.
| Nhìn vào đuôi con số,
| Biết người từ đâu qua.
:::

![Hình 2. Những căn phòng đầu tiên sau khi dọn, mỗi hàng một trăm phòng. Khách của nhà 7 ở thẳng một cột, và mỗi nhà có một cột riêng.](figs/02-vi.svg)

Mười giờ, cả trăm hành lang đã thành một. Bác trực đêm bắt tay Oliver, đúng bàn tay còn đang nắm cái còi.

## Mỗi số một nhà

Mười một giờ, một cậu bé đạp xe mang tin từ thung lũng bên cạnh. Các khách sạn bên ấy cũng đóng cửa rồi. Có nhà 1, nhà 2, nhà 3, ..., mỗi số một nhà, chẳng có nhà nào là nhà cuối cùng, và nhà nào cũng kín phòng. Nhà của bác trực đêm là nhà 0.

Oliver lấy một tờ giấy mới. Lần này hai chữ số không đủ, mà bao nhiêu chữ số cũng không đủ, vì sau nhà 999 còn có nhà 1000. Vậy thì lần lượt từng nhà. Khách của nhà 0 nhận chìa khóa hết đã, rồi mới đến khách của nhà 1.

Nhưng nhà 0 không có vị khách cuối cùng, nên nhà 1 sẽ chẳng bao giờ nhận được chìa khóa. Hôm qua Oliver đã đi dọc hàng gạch thứ nhất trong sân mà không sao tới được hàng thứ hai. Vẫn cái bẫy ấy đang chờ ở đây. Alice nhận ra ngay, vì hôm qua cô bé đứng cạnh $\frac12$ tội nghiệp.

Lối ra cũng vẫn là lối ấy. Một vị khách lại là một cặp số: nhà và phòng cũ. Vậy ta đi theo hàng chéo. Hàng 0 chỉ có vị khách ở nhà 0, phòng 0. Tiếp theo là những người có hai số cộng lại bằng 1, rồi đến những người có tổng bằng 2, và hàng nào cũng có điểm cuối.

| Phòng mới | phòng cũ 0 | phòng cũ 1 | phòng cũ 2 | phòng cũ 3 |
|---|---:|---:|---:|---:|
| nhà 0 | 0 | 2 | 5 | 9 |
| nhà 1 | 1 | 4 | 8 | 13 |
| nhà 2 | 3 | 7 | 12 | 18 |
| nhà 3 | 6 | 11 | 17 | 24 |

![Hình 3. Một lối đi qua mọi nhà. Nó đi chéo lên, từ phòng 0 của một nhà tới nhà 0, rồi lại bắt đầu từ nhà kế tiếp ở phía dưới. Con mèo thì đi chéo xuống. Đi lên cũng được, vì hàng chéo nào cũng có điểm cuối.](figs/03-vi.svg)

Khách ở nhà 3, phòng 2 sẽ đi đâu? Tổng là 5. Các hàng có tổng từ 0 đến 4 gồm $1+2+3+4+5=15$ vị khách, họ ở kín các phòng từ 0 đến 14. Tiếp theo, phòng 15, 16, 17 dành cho các phòng cũ 0, 1, 2. Vậy vị khách này nhận phòng 17, đúng như trong bảng.

Đi ngược lại cũng được. Ai ngủ ở phòng 50? Chín hàng chéo đầu có $9\cdot10/2=45$ vị khách, mười hàng có 55. Vậy người này ở hàng có tổng 9, sau người đầu hàng năm bước. Đó là phòng cũ 5, còn nhà là $9-5=4$.

Thế là khách của mọi nhà, mỗi số một nhà, đều vào vừa một khách sạn. Nói theo lối xếp hàng: nếu có một danh sách các nhóm, và mỗi nhóm lại có danh sách thành viên của nó, thì có một danh sách chung cho tất cả. Vị khách nào từng ngủ ở hai nhà sẽ có tên hai lần, và ta gạch đi một, như đã làm với các phân số.

"Mỗi nhóm một danh sách," giáo sư Abel nói với tách cà phê của ông. "Nhớ hỏi xin danh sách đấy."

Ông nhắc rất phải. Khách của nhà 12 đã đánh mất chìa khóa và quên cả số phòng, nên bác trực đêm đành chịu, chờ đến lúc có người xếp thứ tự cho họ. Với một nhà như thế thì ai đó làm là xong. Với vô hạn nhà như thế, phải chọn thứ tự cho tất cả các nhà cùng một lúc. Trong những quy tắc quen dùng của toán học có một quy tắc cho phép làm thế. Ở đây ta tạm tin, và Truyện 10.8 sẽ xem xét nó. Còn khi có một công thức cho biết thứ tự trong mỗi nhà thì chẳng ai phải chọn gì.

## Nhãn có nhiều con số

Đến trưa thì hành lý tới. Trên chiếc rương đầu tiên ghi ba con số: nhà 1, tầng 2, kệ 3. Bác trực đêm chỉ biết cách làm với hai số. Alice bèn làm hai lần. Hai số đầu, 1 và 2, có tổng là 3. Các hàng chéo trước đó có $1+2+3=6$ chỗ, nên chỗ của chúng là $6+2=8$. Bây giờ chỉ còn hai số, 8 và 3. Tổng là 11, trước đó có $11\cdot12/2=66$ chỗ, nên chỗ của chúng là $66+3=69$. Từ 69 lần ngược ra 8 và 3, rồi từ 8 ra 1 và 2.

![Hình 4. Ba số thành hai, hai số thành một. Theo đúng những bước ấy mà quay về.](figs/04-vi.svg)

Với bốn số thì thêm một bước nữa, với mười số thì chín bước. Nhưng các nhãn không dài bằng nhau. Có rương ghi hai số, có rương ghi mười bảy số, có cái nhãn để trống. Mà chỗ của một cặp số thì không được lẫn với chỗ của một bộ ba. Liệu có cách nào cho mỗi bộ số, dài ngắn tùy ý, một con số riêng, sao cho hai bộ khác nhau không bao giờ trùng?

Việc này phải nhờ các số nguyên tố. Chương 9 đã cho thấy mỗi số tự nhiên từ 2 trở lên là tích của các số nguyên tố theo một cách duy nhất, không kể thứ tự. Vậy cứ để số thứ nhất trong bộ cho biết phải lấy thừa số 2 bao nhiêu lần, số thứ hai cho biết lấy thừa số 3 bao nhiêu lần, số thứ ba dành cho 5, và tiếp tục như thế. Bộ 2, 0, 1 sẽ cho $2^2\cdot3^0\cdot5^1=20$, trong đó $3^0$ là 1, vì không lấy thừa số 3 lần nào.

Nhưng bộ 2, 0, 1, 0 cũng cho $2^2\cdot3^0\cdot5^1\cdot7^0=20$. Số 0 ở cuối không để lại dấu vết nào. Cách chữa rất nhỏ: mỗi số nguyên tố lấy thêm một lần so với con số trong bộ. Khi ấy số 0 cũng để lại một thừa số. Tích thu được gọi là **số khóa** của bộ số.

| Bộ số | Tích | Số khóa |
|---|---|---:|
| 2, 0, 1 | $2^3\cdot3^1\cdot5^2$ | 600 |
| 1 | $2^2$ | 4 |
| 1, 0 | $2^2\cdot3^1$ | 12 |
| để trống | chẳng lấy gì | 1 |

![Hình 5. Số khóa 600 được tháo rời. Đếm số lần có mặt của mỗi số nguyên tố, bớt đi một, là ra bộ số.](figs/05-vi.svg)

Thử với 90. Ta có $90=2\cdot3^2\cdot5$, nên các số nguyên tố 2, 3, 5 có mặt một lần, hai lần và một lần. Bớt mỗi chỗ một, ta được bộ 0, 1, 0. Còn 10? Đó là $2\cdot5$, đáng lẽ phải có thừa số 3 thì lại hổng. Không bộ số nào có số khóa này. Cũng chẳng sao, danh sách có chỗ trống vẫn dùng được.

## Mọi thứ viết được ra giấy

Trên thành chiếc xe đỗ trước cửa có sơn ba chữ cái CAB, tiếng Anh nghĩa là xe chở khách thuê. Nếu viết 0 thay cho A, 1 thay cho B và 2 thay cho C, thì CAB là bộ 2, 0, 1, và chiếc xe có số khóa 600. Cả bảng chữ cái, dấu cách, dấu phẩy cũng được phát số như thế. Vậy văn bản nào cũng có số khóa, dài bao nhiêu cũng được, vì văn bản nào rồi cũng có chỗ hết.

Bác trực đêm ngẫm nghĩ suốt một tách cà phê. Thư của bà dì có số khóa, công thức nấu ăn, sổ khách, bài chứng minh cũng có, và những bài thơ đã viết hay sẽ viết, bài nào cũng có. Tất cả những gì có thể viết ra bằng chữ đứng trên một cái kệ dài vô tận, văn bản này sau văn bản kia, và cái kệ ấy đếm được. Dĩ nhiên phần lớn những thứ đứng trên đó là vô nghĩa, và cái kệ không mách ta sách hay nằm ở đâu.

Danh sách kiểu này được dùng hằng ngày. Một máy tính đi tìm mật khẩu hay tìm một bài chứng minh sẽ thử mọi văn bản có một chữ cái, rồi hai chữ cái, rồi ba chữ cái. Nếu có văn bản cần tìm thì văn bản ấy có một chỗ trong danh sách, và cuộc tìm kiếm sẽ đi tới chỗ đó. Chỉ có điều, có thể phải chờ lâu khủng khiếp.

## Con đường đã đi

![Hình 6. Cái gì dựa trên cái gì. Lối đi chéo mở ra hai ngả, các số nguyên tố mở ra ngả thứ ba, và cả ba cùng dẫn tới một danh sách.](figs/06-vi.svg)

Hai nhóm, một trăm nhóm, hay mỗi số một nhóm: nếu nhóm nào cũng có danh sách thì tất cả gộp lại cũng có một danh sách. Các cặp số có danh sách, các bộ ba có danh sách, và gộp mọi bộ số hữu hạn lại cũng có. Buổi tối, bác trực đêm đọc to những điều vừa học được, còn con mèo ngủ luôn trên chiếc va li của phòng 907.

::: {.verse}
**Cái kệ dài**

| Lá thư, câu hát, bài thơ,
| Dài bao nhiêu cũng có giờ hết thôi.
| Hết là có số khóa rồi,
| Kệ dài có chỗ, chẳng rơi tờ nào.
|
| Còn người đánh trống thì sao?
| Nhịp không có cuối, khóa vào được đâu!
:::

Mà có một cái trống thật. Một người gầy gò đeo trống sau lưng đã đứng ở cửa một lúc lâu và nghe được mấy câu cuối. Điệu trống của anh không bao giờ dừng, anh bảo, mỗi số một nhịp. Vậy mà anh vẫn có một danh sách các điệu trống, không thiếu điệu nào. Có thể có một danh sách như thế không?

## Bí mật toán học

> **Hai nhóm, một trăm nhóm.** Gộp hữu hạn tập hợp đếm được lại, ta vẫn được một tập hợp đếm được.
>
> **Các cặp.** Nếu $A$ và $B$ đếm được thì tích Descartes $A\times B$, tức là tập hợp mọi cặp $(a;b)$, cũng đếm được. Với các bộ ba, bộ bốn hay bộ có độ dài cố định bất kỳ cũng vậy.
>
> **Mỗi số một tập hợp.** Nếu $A_0,A_1,A_2,\dots$ đếm được, và mỗi tập hợp đã có sẵn một danh sách, thì hợp của chúng $A_0\cup A_1\cup A_2\cup\dots$ cũng đếm được. Phần tử thứ $n$ của $A_k$ nhận chỗ $\frac{(k+n)(k+n+1)}2+n$.
>
> **Các bộ số hữu hạn.** Tập hợp mọi bộ hữu hạn các số tự nhiên là đếm được. Bộ $a_1,a_2,\dots,a_r$ có số khóa
> $$2^{a_1+1}\cdot3^{a_2+1}\cdot5^{a_3+1}\cdots p_r^{\,a_r+1}.$$

Dấu $\cup$ đọc là "hợp", và phần tử nằm trong hai tập hợp chỉ tính một lần. Dấu $\times$ giữa hai tập hợp tạo ra mọi cặp, phần tử thứ nhất lấy từ tập hợp bên trái, phần tử thứ hai lấy từ tập hợp bên phải. Còn $p_r$ là số nguyên tố thứ $r$, nên $p_1=2$, $p_2=3$ và $p_3=5$. Không được bỏ chữ "hữu hạn" ở phần cuối. Một dãy vô tận không có số nguyên tố nào là cuối cùng, và phép nhân chẳng bao giờ xong.

Với tập hợp mọi cặp $(a;b)$, ta dùng hai danh sách. Phần tử $a$ có chỗ $m$ trong danh sách thứ nhất, $b$ có chỗ $n$ trong danh sách thứ hai, và cặp $(m;n)$ có chỗ trên lối đi chéo.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Gộp trăm danh sách thành một | Nhà nằm ở hai chữ số cuối | Gộp một số cố định các danh sách |
| Mỗi số một danh sách | Lối đi chéo lên | Gộp vô hạn danh sách |
| Nhóm nào cũng phải có danh sách | Khách nhà 12 quên mất số phòng | Biết cần có gì trước khi bắt đầu |
| Số khóa | 600 của chữ CAB | Một con số cho một bộ hữu hạn dài tùy ý |
| Lấy thêm một lần | Số 0 cũng để lại dấu vết | Phân biệt 2, 0, 1 với 2, 0, 1, 0 |

## Thử nghĩ xem

1. Một trăm nhà dọn theo cách của Oliver. Khách ở nhà 58, phòng 3 sẽ đi đâu? Ai ngủ ở phòng 1250?
2. Mỗi số có một nhà. Khách ở nhà 2, phòng 6 sẽ đi đâu? Ai ngủ ở phòng 30?
3. Tìm số khóa của bộ 0, 0, 0 và tìm bộ có số khóa 1620.
4. Vì sao 42 không phải là số khóa?
5. Có người nói: "Văn bản nào cũng hữu hạn, nên chỉ có hữu hạn văn bản." Chỗ sai nằm ở bước nào?

::: {.answers}
**Lời giải.** 1. Phòng 358. Ngủ ở phòng 1250 là khách của nhà 50, phòng 12. 2. Tổng là 8, trước đó có $8\cdot9/2=36$ phòng, và $36+6=42$. Trước phòng 30 có 28 phòng với tổng từ 0 đến 6, vậy tổng là 7 và phòng cũ là 2: nhà 5, phòng 2. 3. $2\cdot3\cdot5=30$. $1620=2^2\cdot3^4\cdot5$, nên bộ số là 1, 3, 0. 4. $42=2\cdot3\cdot7$, bị hổng ở chỗ đáng lẽ là 5. 5. Ở chữ "nên". Văn bản nào cũng có chỗ hết, nhưng không có văn bản dài nhất, vì lúc nào cũng viết thêm được một chữ. Tập hợp các văn bản đếm được và vô hạn.
:::

## Ghi chú lịch sử

**Bài chứng minh của một người bạn.** Cuối năm 1873, Georg Cantor viết thư hỏi Richard Dedekind rằng có thể ghép cặp các số trên trục số với 0, 1, 2, 3, ... hay không. Trong thư trả lời, Dedekind chứng minh rằng làm được như thế với mọi số là nghiệm của một phương trình có hệ số nguyên, chẳng hạn $x^2=2$. Một phương trình như vậy là một bộ hữu hạn các số nguyên, và chỉ có hữu hạn nghiệm, nên bộ số ấy cùng với chỗ đứng của nghiệm là đủ để gọi tên mỗi số. Kết quả này nằm trong bài báo năm 1874 của Cantor. Nó gây ra chuyện khó xử giữa hai người, vì Cantor đã dùng ý tưởng của bạn mình.

*Nguồn: Stanford Encyclopedia of Philosophy, "The Early Development of Set Theory".*

**Bài chứng minh cũng có số.** Năm 1931, Kurt Gödel gán số cho các công thức và các chứng minh của một lý thuyết về số. Một cách thường dùng là lấy lũy thừa của các số nguyên tố. Nhờ thế, một câu nói về các con số có thể nói về các chứng minh. Ngày nay người ta gọi đó là số Gödel.

*Nguồn: Stanford Encyclopedia of Philosophy, "Kurt Gödel".*
