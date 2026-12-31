---
title: Bưu điện ngày Chủ nhật
form: 2
quote: "Chủ nhật nghỉ. Ai có số nguyên tố xin để ở cửa hông."
by: "Giấy dán trên cửa bưu điện"
---

Ăn sáng xong là đội lính lên đường. Hai mươi ba chiếc bát rửa sạch nằm trên giá, còn bà trưởng bưu điện vẫn đang ngủ. Trên bức tường sau quầy vẫn treo tấm bảng để tập, có hai số 3233 và 17. Ngăn kéo đựng các mặt số để mở, bên cạnh là một lọ đậu đỏ và đậu trắng. Mèo Euclid nằm trên bàn cân, nặng bằng hai trăm lá thư.

Oliver dậy sớm vì câu hỏi hôm thứ Bảy. Có phải chỉ số 2753 mới mở được ổ khóa của nhà vua không? Cậu định bắt đầu từ một ổ khóa thật nhỏ, nhỏ đến mức có thể thử hết mọi số. Bạn cùng thử với cậu nhé.

## Phòng thí nghiệm

### 1. Chiếc chìa khóa thứ hai

Ổ khóa nhỏ có hai số 55 và 3. Lời nhắn là một số từ 0 đến 54. Muốn đóng, ta đặt tay quay ở lời nhắn rồi quay 3 vòng trên đồng hồ 55 giờ. Muốn mở, ta đặt tay quay ở số trên bưu thiếp rồi quay $d$ vòng.

Lời nhắn trở lại, tức là mở ra đúng như lúc đầu, khi quay xong ta gặp lại chính số ấy. Ta có $55=5\cdot11$. Đồng hồ 5 giờ về nhà sau 4 vòng quay, đồng hồ 11 giờ sau 10 vòng, nên cả hai cùng ở nhà sau $4\cdot10=40$ vòng. Mà $3\cdot27=81=2\cdot40+1$. Vậy 27 vòng quay mở được mọi tấm bưu thiếp, giống như 2753 vòng của nhà vua với ổ khóa của ông. Còn số vòng nào khác cũng làm được thế không?

::: {.play #second-key}
![Hình 1. 55 lời nhắn, khi mở bằng một vòng quay. Chín lời nhắn trở lại, bốn mươi sáu thì không.](figs/01-vi.svg)

**Trong các số vòng quay từ 1 đến 40, có phải chỉ 27 mới đưa được cả 55 lời nhắn trở lại không?** Hãy trả lời có hoặc không trước đã, rồi mới đổi số vòng quay.

Mỗi ô là một lời nhắn. Dòng cho biết số dư khi chia cho 5, cột cho biết số dư khi chia cho 11, như trong bảng mười lăm ô (truyện 9.6). Ô sẫm màu có chữ số trắng là lời nhắn trở lại được.

Làm trên giấy: lấy lời nhắn 2. Trên bưu thiếp sẽ là số 8. Hãy nhân với 8, nhân mãi trên đồng hồ 55 giờ, ghi lại từng giờ cho đến khi gặp số 2. Đếm xem đã quay mấy vòng. Rồi làm lại với lời nhắn 3, có số trên bưu thiếp là 27.
:::

Tìm được chìa nào thì ghi lại chìa ấy. Câu trả lời nằm sau thí nghiệm thứ ba.

### 2. Năm hạt đậu xếp hàng

Bạn cần năm hạt đậu đỏ và năm hạt đậu trắng. Lấy năm hạt xếp thành một hàng, màu nào cũng được. Nhấc hạt đầu tiên lên rồi đặt xuống cuối hàng. Làm thế nhiều lần, mỗi lần ghi lại hàng đậu, cho đến khi gặp lại hàng ban đầu. Bạn được bao nhiêu hàng khác nhau? Có thể là hai, ba hay bốn hàng không? Hãy đoán, rồi thử với những hàng khác.

Năm chỗ, hai màu, vậy có $2^5=32$ hàng. Hai hàng trong số đó chỉ có một màu, chuyển hạt cũng chẳng thay đổi gì. Mỗi hàng trong 30 hàng còn lại phải sau năm lần chuyển mới trở lại lần đầu. Vậy 30 hàng ấy chia thành sáu nhóm, mỗi nhóm năm hàng. Nếu uốn hàng đậu thành vòng tròn thì mỗi nhóm chỉ là một chuỗi hạt, và năm hàng ấy chỉ khác nhau ở hạt bắt đầu.

![Hình 2. Sáu chuỗi năm hạt có đủ hai màu. Bên dưới là một hàng bốn hạt, mới chuyển hai lần đã trở lại như cũ.](figs/02-vi.svg)

| Số hạt trong hàng | Số hàng | Một màu | Hai màu | Các hàng hai màu chia nhóm ra sao |
|---:|---:|---:|---:|---|
| 4 | 16 | 2 | 14 | ba nhóm 4 hàng, một nhóm 2 hàng |
| 5 | 32 | 2 | 30 | sáu nhóm 5 hàng |
| 6 | 64 | 2 | 62 | chín nhóm 6 hàng, hai nhóm 3 hàng, một nhóm 2 hàng |
| 7 | 128 | 2 | 126 | mười tám nhóm 7 hàng |

Vì sao với 5 hạt và 7 hạt thì không có nhóm nhỏ? Giả sử một hàng năm hạt trở lại lần đầu sau $k$ lần chuyển. Khi ấy sau $2k$, $3k$, ... lần chuyển hàng cũng trở lại. Sau năm lần chuyển thì hàng nào cũng trở lại, vì mỗi hạt đã đi trọn một vòng. Nếu 5 không chia hết cho $k$ thì còn dư ra vài lần chuyển, ít hơn $k$, và chỉ sau mấy lần ấy hàng đã trở lại rồi. Vậy 5 chia hết cho $k$. Nhưng 5 là số nguyên tố, nên $k$ là 1 hoặc 5. Mà hàng nào mới chuyển một lần đã trở lại thì chỉ có một màu.

Với số nguyên tố $p$ nào cũng thế, cho nên $2^p-2$ chia hết cho $p$. Nếu đậu có $a$ màu thì có $a^p$ hàng, trong đó $a$ hàng chỉ có một màu. Các hàng còn lại chia thành những nhóm $p$ hàng, nên $a^p-a$ chia hết cho $p$. Nói theo đồng hồ $p$ giờ: quay $p$ vòng với số $a$ thì kim đến giờ của $a$. Nếu giờ ấy không phải là 0 thì giản ước được một thừa số $a$ (truyện 9.4), và quay $p-1$ vòng thì kim đến 1. Đó là định lý Fermat (truyện 9.5), lần này chứng minh bằng đậu.

### 3. Con số trong đầu người bạn

Hãy bảo một người bạn nghĩ ra một số từ 0 đến 104. Bạn ấy chỉ cho biết ba số dư, khi chia số ấy cho 3, cho 5 và cho 7. Bạn tính theo dòng phấn trên tường bếp: nhân số dư thứ nhất với 70, số dư thứ hai với 21, số dư thứ ba với 15. Cộng lại, rồi bớt đi 105 cho đến khi còn lại một số nhỏ hơn 105. Phải bớt 105 nhiều nhất mấy lần? Hãy đoán trước khi xem bảng.

| Bạn ấy nói | Bạn cộng | Bớt 105 | Số đã nghĩ |
|---|---|---|---:|
| 1, 2, 3 | 70 + 42 + 45 = 157 | một lần | 52 |
| 0, 4, 6 | 0 + 84 + 90 = 174 | một lần | 69 |
| 2, 0, 5 | 140 + 0 + 75 = 215 | hai lần | 5 |

![Hình 3. Ba số nghĩ trong đầu, ba tổng. Phần thò ra sau đoạn 105 cuối cùng chính là số phải tìm.](figs/03-vi.svg)

Các số dư lớn nhất có thể có là 2, 4 và 6. Khi ấy tổng là $140+84+90=314$, bớt hai lần thì còn 104. Vậy bao giờ hai lần cũng đủ. Vì sao trò này lần nào cũng đúng thì truyện 9.6 đã nói. Người bạn kia chọn số nào trong 105 số cũng được, miễn là chia cho đúng.

### 4. Ổ khóa nhỏ trả lời

Ở thí nghiệm đầu, bạn đã tìm được những số vòng nào? Với vài số vòng quay, kết quả như sau:

| Số vòng để mở | Tổng số vòng, kể cả 3 vòng lúc đóng | Trở lại trên đồng hồ 5 giờ | Trở lại trên đồng hồ 11 giờ | Số lời nhắn trở lại |
|---:|---:|---:|---:|---:|
| 1 | 3 | 3 trong 5 | 3 trong 11 | 9 |
| 3 | 9 | 5 trong 5 | 3 trong 11 | 15 |
| 7 | 21 | 5 trong 5 | 11 trong 11 | **55** |
| 17 | 51 | 3 trong 5 | 11 trong 11 | 33 |
| 27 | 81 | 5 trong 5 | 11 trong 11 | **55** |

Có chiếc chìa thứ hai, đó là số 7. Với chìa ấy, số 8 trên bưu thiếp đi qua các giờ 8, 9, 17, 26, 43, 14 rồi đến 2.

Hãy nhìn các dòng và các cột. Quay 3 vòng thì có những cột đầy trọn. Tổng cộng là 9 vòng, bằng hai lần 4 thêm 1, nên trên đồng hồ 5 giờ mọi số đều về đúng chỗ. Quay 17 vòng thì có những dòng đầy trọn. Tổng cộng là 51 vòng, bằng năm lần 10 thêm 1, nên lần này đồng hồ 11 giờ đúng mà đồng hồ kia thì không. Quay 7 vòng thì tổng cộng là 21. Số ấy bằng năm lần 4 thêm 1, lại cũng bằng hai lần 10 thêm 1. Mới sau 20 vòng, hai đồng hồ đã cùng ở nhà.

Vậy $d$ là chìa khóa khi $3d$ lớn hơn một bội của 20 đúng 1 đơn vị. Đó là các số 7, 27, 47, ..., mỗi lần thêm 20. Vì sao không còn số nào khác? Hãy đi theo lời nhắn 2. Trên đồng hồ 5 giờ, kim đi qua 2, 4, 3, 1 rồi lặp lại đúng bốn giờ ấy. Vậy kim chỉ số 2 chỉ khi tổng số vòng lớn hơn một bội của 4 đúng 1 đơn vị. Trên đồng hồ 11 giờ, kim đi qua 2, 4, 8, 5, 10, 9, 7, 3, 6, 1 rồi lặp lại. Ở đó kim chỉ số 2 chỉ khi tổng số vòng lớn hơn một bội của 10 đúng 1 đơn vị. Chìa khóa thì phải đúng trên cả hai đồng hồ. Vậy $3d-1$ là bội của 4 và của 10, do đó là bội của 20.

Còn nhà vua? Hai đồng hồ của ông về nhà sau 60 vòng và sau 52 vòng. Bội chung nhỏ nhất là $780=13\cdot60=15\cdot52$, bằng một phần tư của 3120. Hãy đi qua các số 781, 1561, 2341, ..., mỗi lần thêm 780. Số thứ chín là số đầu tiên chia hết cho 17:

$$17\cdot413=7021=9\cdot780+1.$$

Nhà vua có thể mở mọi tấm bưu thiếp bằng 413 vòng quay thay cho 2753. Nhờ máy tính đóng rồi mở thử cả 3233 lời nhắn theo cách ấy thì thấy lời nhắn nào cũng trở lại. Không có chìa nào nhỏ hơn. Máy tính cũng cho thấy trên hai đồng hồ của nhà vua, lời nhắn 2 chỉ về nhà sau các bội của 60 và của 52.

## Câu đố

Bốn câu đầu chỉ cần một cây bút chì. Bốn câu sau lâu hơn, có khi phải đứng dậy đi đi lại lại mới nghĩ ra.

1. Trên đồng hồ 11 giờ, số 10 đứng ngay trước số 0 một bước. Hãy tìm một quy tắc cho phép chia cho 11, giống như quy tắc số chín, rồi dùng nó để thử số 918 082.
2. Hai chữ số cuối của $3^{100}$ là gì? Xin đừng viết cả số ấy ra.
3. Tích $1\cdot2\cdot3\cdots100$ có tận cùng là nhiều chữ số 0. Có bao nhiêu chữ số 0 như thế?
4. Một trăm ngăn thư có cửa, cửa nào cũng đang đóng. Người lính thứ nhất đi qua, cửa nào cũng đổi một lần: đang đóng thì mở, đang mở thì đóng. Người thứ hai chỉ đổi các cửa 2, 4, 6, ..., người thứ ba các cửa 3, 6, 9, ..., cứ thế đến người thứ một trăm. Cuối cùng những cửa nào mở?
5. Lấy một số nguyên tố lớn hơn 3, bình phương lên rồi bớt đi 1. Từ 5 ta được 24, từ 7 được 48, từ 11 được 120, từ 13 được 168. Vì sao kết quả bao giờ cũng là bội của 24?
6. Chứng tỏ rằng $n^5-n$ chia hết cho 30 với mọi số tự nhiên $n$. Hãy nhờ đến ba đồng hồ nhỏ.
7. Hãy viết một dòng phấn kiểu 70, 21, 15 cho ba cách xếp: mỗi hàng ba người, bốn người và năm người. Một đội có ít hơn 60 người, ba hàng cuối có 2, 3 và 4 người. Đội ấy có bao nhiêu người?
8. Một người lính thấy tấm bưu thiếp 2790 trên đường đến chỗ nhà vua. Anh không biết lời nhắn. Thế mà anh vẫn làm được tấm bưu thiếp của lời nhắn lớn gấp đôi. Làm thế nào? Ổ khóa là ổ khóa có hai số 3233 và 17.

::: {.answers}
**Lời giải.**

1. Mỗi lần sang chữ số đứng trước là một lần nhân với 10, mà số 10 đứng cùng giờ với $-1$. Vậy từ phải sang trái, các chữ số lần lượt được cộng rồi trừ. Ở đây $2-8+0-8+1-9=-22$, là một bội của 11. Vậy 918 082 cũng là bội của 11, cụ thể là $11\cdot83\,462$.
2. Là 01. Hãy nhìn đồng hồ 100 giờ. Số $3^{10}=59\,049$ đứng ở 49, và $49^2=2401$ đứng ở 1. Vậy $3^{20}$ đã về nhà, và $3^{100}$ là năm lần về nhà.
3. Có 24 chữ số 0. Mỗi chữ số 0 cần một số 2 và một số 5 trong công thức. Từ 1 đến 100 có 20 bội của 5, trong đó bốn số 25, 50, 75 và 100 góp thêm một số 5 nữa. Số 2 thì thừa đủ, vì có tới 50 số chẵn.
4. Các cửa 1, 4, 9, 16, 25, 36, 49, 64, 81 và 100. Cửa số $n$ được đổi mỗi ước của $n$ một lần. Các ước đi thành cặp, $d$ đi với $n/d$, nên có một số chẵn các ước, trừ khi có một ước bắt cặp với chính mình. Điều đó chỉ xảy ra với các số chính phương.
5. Số nguyên tố ấy không chia hết cho 3, nên trên đồng hồ 3 giờ số ấy đứng ở 1 hoặc 2, mà hai bình phương 1 và 4 đều đứng ở 1. Số ấy là số lẻ, nên trên đồng hồ 8 giờ đứng ở 1, 3, 5 hoặc 7, mà các bình phương 1, 9, 25 và 49 đều đứng ở 1. Bớt đi 1 thì cả hai đồng hồ chỉ số 0. Vậy kết quả chia hết cho 3 và cho 8. Hai số này không có ước chung nào ngoài 1, nên kết quả chia hết cho 24.
6. Trên đồng hồ 5 giờ, $n^5$ đứng cùng chỗ với $n$ (thí nghiệm 2). Trên đồng hồ 2 giờ cũng vậy, vì 0 vẫn là 0 và 1 vẫn là 1. Trên đồng hồ 3 giờ, $n^3$ đứng cùng chỗ với $n$, nên $n^5=n^3\cdot n^2$ đứng cùng chỗ với $n\cdot n^2=n^3$, tức là lại cùng chỗ với $n$. Vậy $n^5-n$ chia hết cho 2, cho 3 và cho 5. Đó là ba số nguyên tố khác nhau, nên $n^5-n$ chia hết cho 30.
7. Dòng phấn là 40, 45, 36, bớt đi 60. Số 40 chia cho 3 dư 1, chia hết cho 4 và cho 5, hai số kia cũng tương tự. $2\cdot40+3\cdot45+4\cdot36=359$, bớt năm lần 60 thì còn 59. Có một cách nghĩ nhanh hơn: thêm một người nữa thì cả ba kiểu xếp hàng đều vừa đủ. Vậy đội có $60-1$ người.
8. Anh đóng khóa cho lời nhắn 2, việc này không cần chìa. Số $2^{17}=131\,072$ cho tấm bưu thiếp 1752. Rồi anh nhân hai số trên hai tấm bưu thiếp: $2790\cdot1752=4\,888\,080$ đứng ở 3017. Mười bảy vòng quay với số 2 cùng mười bảy vòng quay với lời nhắn cũng bằng mười bảy vòng quay với hai lần lời nhắn. Nhà vua mở tấm 3017 và đọc được 130. Cuốn sổ nhỏ không có câu 130, chắc ông sẽ lấy làm lạ.
:::

## Sổ tay của cả chương

| Câu hỏi trong ngày | Câu trả lời | Chỗ phải cẩn thận |
|---|---|---|
| Những bưu kiện nào không chịu chia? | Các số nguyên tố, có đúng hai ước dương | 1 không phải số nguyên tố. Muốn chứng minh một số là nguyên tố thì thử các số nguyên tố đến căn bậc hai của nó |
| Cuốn album có khi nào đủ không? | Không. Lấy tích các số trong danh sách rồi cộng 1 thì chia cho số nào trong danh sách cũng dư 1 | Số mới ấy chưa chắc là số nguyên tố |
| Mỗi số có mấy công thức? | Từ 2 trở lên, mỗi số có một công thức duy nhất, không kể thứ tự | Phải nhờ đến bổ đề Euclid, và ở Phố Chẵn thì câu này sai |
| Trên đồng hồ được làm những phép tính nào? | Cộng, trừ, nhân, và cứ thay bằng số dư dọc đường | Chỉ giản ước một thừa số nguyên tố cùng nhau với $n$ |
| Khi nào kim lại ở số 1? | Trên đồng hồ $p$ giờ là sau $p-1$ vòng quay với số $a$, nếu $p\nmid a$. Nói chung là sau $\varphi(n)$ vòng, nếu $\gcd(a,n)=1$ | Nhiều khi kim về sớm hơn. Số 341 qua được phép thử với số 2 mà không phải số nguyên tố |
| Các hàng cuối có cho biết số lính không? | Có, nếu số lính nhỏ hơn tích các độ dài của hàng | Các độ dài phải đôi một nguyên tố cùng nhau |
| Làm sao để ai cũng đóng được mà chỉ một người mở được? | $ed$ lớn hơn một bội của $\varphi(n)$ đúng 1 đơn vị | Chưa ai chứng minh được rằng người khác không mở nổi |

::: {.verse}
**Hai kim về một cửa**

| Bốn vòng, kim nọ về nhà,
|     Kim kia phải chục vòng xa mới về.
| Hai mươi vòng, đứng cận kề,
|     Hai kim một cửa, chẳng hề đợi nhau.
|
| Vua nhân hai số từ đầu
|     Thành ba nghìn mấy, quay lâu mỏi người.
| Một phần tư đã đủ rồi,
|     Hai kim khi ấy đã ngồi cạnh nhau.
|
| Chìa vua mở được, hỏng đâu,
|     Có điều kim phải đi lâu hơn nhiều.
:::

## Cánh cửa tiếp theo

Buổi tối, bà trưởng bưu điện đi dép lê xuống nhà và mở cuốn album. Từ hôm thứ Ba, bà đã biết là sẽ không bao giờ đủ tem. Alice muốn sắp xếp cho gọn, nên viết một số thứ tự nhỏ dưới mỗi con tem. Tem 2 mang số thứ tự 1, tem 3 mang số 2, tem 5 mang số 3. Tem 53 mang số 16, điều này Oliver xác nhận được.

Rồi cô dừng bút giữa chừng. Không có số nguyên tố cuối cùng, vậy việc này cứ thế kéo dài không hết. Số nguyên tố nào cũng có một số thứ tự, và từ 1 trở đi số thứ tự nào cũng có một số nguyên tố. Không bên nào có ai bị thừa ra. Thế thì các số nguyên tố cũng nhiều bằng các số thứ tự 1, 2, 3, ... hay sao?

Oliver không chịu. Trong một trăm số đầu tiên chỉ có 25 số nguyên tố, còn đi xa nữa thì gặp cả trăm số liền nhau không có số nguyên tố nào (truyện 9.2). Cậu bảo một phần thì phải nhỏ hơn cả cái nguyên, ai ăn bánh ngọt mà chẳng biết.

Giáo sư Abel đặt lên quầy một tấm bưu thiếp, không hề viết bằng mật mã. Thiếp gửi từ một khách sạn. Khách sạn đã kín chỗ, người gác đêm viết, và xin mời mọi người cứ đến, ai cũng sẽ có phòng.

Không có số nguyên tố cuối cùng. Vậy có bao nhiêu số nguyên tố, và mọi đống không có cuối có lớn bằng nhau không?
