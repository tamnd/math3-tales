---
title: Mười ba chiếc ô
form: 2
quote: "Ô là thứ ta có cho đến lúc trời mưa."
by: "Tục ngữ của khách trọ, thêu trên một chiếc gối tựa"
---

Chưa đến giờ ăn sáng mà Oliver đã chuyển cả giá ô mười một lần.

Giá ô ở sảnh hình tròn, có mười hai lỗ, và cậu làm đúng theo cách của bác trực đêm tối qua. Chiếc nào cũng dời sang lỗ mang số liền sau: ô ở lỗ 1 sang lỗ 2, ô ở lỗ 2 sang lỗ 3, cứ thế vòng quanh giá. Xong đâu đấy, cậu đứng đó, một tay cầm chiếc ô của lỗ 12, tay kia cầm chiếc ô của Alice, còn trước mặt là đúng một lỗ trống.

Cậu thử xoay theo chiều ngược lại. Cậu quay lưng về phía giá ô mà làm, phòng khi nó hay thẹn.

"Ở khu nhà phụ thì được ngay mà," cậu ấm ức, và một giọt nước lăn vào tay áo.

Ai trong sảnh cũng tin chắc rằng ở đây không thể được. Lạ một nỗi, không ai nói được vì sao. Mười một lần hỏng chưa phải là lý do. Tờ hóa đơn tối qua đã dạy họ rằng một cách ghép hỏng chưa có nghĩa là cách nào cũng hỏng, mà mười một cách thì cũng vậy. Biết đâu cách thứ mười hai mới là cách khôn ngoan.

## Thử thì chậm quá

Có tất cả bao nhiêu cách? Ở mỗi cách, lỗ nào cũng nhận một chiếc ô, và Oliver mong có một cách mà cắm xong thì tay cậu không còn chiếc nào. Lỗ thứ nhất nhận chiếc nào trong 13 chiếc ô cũng được, lỗ thứ hai nhận chiếc nào trong 12 chiếc còn lại cũng được, và cứ thế cho đến khi lỗ cuối cùng được chọn một trong 2 chiếc. Vậy số cách cắm đầy giá ô là

$$13\cdot12\cdot11\cdots3\cdot2=6\,227\,020\,800.$$

Nếu mỗi giây Oliver thử một cách, và nhịn luôn bữa sáng, cậu sẽ bận trong 197 năm. Lần nào cậu cũng còn lại một chiếc trên tay. Mà sau chừng ấy năm, cậu mới chỉ biết chuyện 13 chiếc ô với 12 lỗ, và thế nào cũng có người hỏi: vậy 14 chiếc ô với 13 lỗ thì sao?

Cho nên ta cần một lý do, và nên là một lý do dùng được cho mọi giá ô cùng lúc. Trước hết hãy nói xem giá ô thuộc loại nào. Các lỗ của nó làm thành một nhóm **hữu hạn**: ta ghép cặp được chúng với các số từ 1 đến 12, hay nói chung là với các số từ 1 đến một số tự nhiên $n$ nào đó. Nhóm không có gì cả cũng hữu hạn, với $n=0$. Hữu hạn không có nghĩa là ít. Con số ở trên cũng hữu hạn.

Còn đây là điều cần chứng minh: cho $n+1$ vật vào $n$ chỗ thì có hai vật chung một chỗ. Dù xoay xở thế nào, vẫn có hai chiếc ô phải đứng chung một lỗ.

## Bịt từng lỗ một

Alice không chuyển chiếc ô nào. Cô bé đặt một câu hỏi. Giả sử có một ông khoác lác bước vào sảnh và nói: "Tôi đã cắm 13 chiếc ô vào 12 lỗ mà không chiếc nào phải chung lỗ." Thế thì điều gì sẽ xảy ra?

Cô chỉ nhìn lỗ 12, và chiếc ô của mình, tức là ô số 13. Có ba trường hợp, và trường hợp nào cô cũng đưa được ô của mình vào lỗ 12.

| Lỗ 12 của ông khoác lác | Alice làm gì | Có ô nào phải chung lỗ không? |
|---|---|---|
| đang cắm ô 13 | không làm gì | không |
| đang trống | chuyển ô 13 vào đó | không, vì lỗ ấy vốn trống |
| đang cắm một chiếc khác | cho hai chiếc đổi chỗ | không, lỗ nào vẫn giữ số ô như cũ |

Rồi cô rút chiếc ô của mình ra và lấy một cái đĩa đậy lỗ 12 lại.

![Hình 1. Trường hợp thứ ba, vẽ với 5 chiếc ô và 4 lỗ cho gọn. Các ô mang chữ từ A đến E, và E là ô của Alice. B và E đổi chỗ, rồi lỗ cuối bị đậy lại. Nếu trước đó không chiếc nào phải chung lỗ thì bây giờ cũng vậy.](figs/01-vi.svg)

Bây giờ ông khoác lác còn gì? Còn 12 chiếc ô trong 11 lỗ, và vẫn không chiếc nào phải chung lỗ. Thế thì Alice lại làm y như vậy với lỗ 11, rồi với lỗ 10. Mỗi bước bớt đi một chiếc ô và một lỗ.

| Số ô | 13 | 12 | 11 | ... | 3 | 2 |
|---|---:|---:|---:|---:|---:|---:|
| Số lỗ | 12 | 11 | 10 | ... | 2 | 1 |

Đến cuối cùng, ông khoác lác có 2 chiếc ô trong 1 lỗ, và vẫn quả quyết rằng chúng không chung lỗ. Lúc này thì ai cũng thấy là ông sai. Bước nào của Alice cũng đúng, vậy cái sai đã có từ đầu. Không ai cắm được 13 chiếc ô vào 12 lỗ mà không để hai chiếc chung lỗ, dù thử lâu đến đâu.

Số 13 ở đây cũng chẳng có gì đặc biệt. Với 14 chiếc ô và 13 lỗ, chỉ thêm một bước là xuống tới cùng một chỗ cuối. Và với $n$ lỗ, $n$ là số nào cũng được, nếu cắm được $n+1$ chiếc mà không phải chung thì cứ xuống từng bước, ta sẽ cắm được 2 chiếc vào 1 lỗ mà không phải chung. Điều ấy không thể có. Đó là cầu thang thắp đèn của Chương 7, tên là quy nạp. Lần này Alice đi xuống.

![Hình 2. Các bậc đi xuống từ 13 chiếc ô đến 2 chiếc. Nếu bậc trên cùng làm được thì điều đó truyền xuống tận bậc dưới cùng, mà ở bậc dưới cùng thì không làm được.](figs/02-vi.svg)

Bác trực đêm nhắm mắt nghĩ đến khu nhà phụ của mình. Ở đó mà đóng lại một cửa thì còn bao nhiêu cửa? Vẫn nhiều như trước! Trong một hành lang không có điểm cuối, những bước đi xuống chẳng bao giờ tới được bậc dưới cùng, nên lý lẽ của Alice không nói gì về nơi ấy. Và như thế mới phải, vì ở khu nhà phụ, cách dời phòng làm được thật.

::: {.verse}
**Ông khoác lác**

| Mười ba ô ướt đẫm
| Cắm vào mười hai lỗ.
| Ông đội mũ khoe rằng
| Chẳng chiếc nào chung chỗ.
|
| Alice rút một chiếc,
| Lỗ cuối đậy đĩa lên.
| "Mười hai trong mười một,
| Ông vẫn bảo là yên?"
|
| Rút dần rồi đậy dần,
| Còn đúng hai ô ướt
| Đứng chung một lỗ thôi:
| Chẳng ai khoe thêm được.
:::

## Vì sao đếm được

Alice đếm số ô trên giá từ phía cửa vào phía tường, được 12. Oliver đếm từ phía tường ra phía cửa, cũng được 12. Nhưng sao lại phải bằng nhau? Hai người đếm theo hai thứ tự khác hẳn nhau kia mà.

Giả sử Oliver đếm được 13. Thế thì cậu đã ghép những chiếc ô với các số từ 1 đến 13, còn Alice ghép cũng những chiếc ô ấy với các số từ 1 đến 12. Làm hai phép ghép liền nhau, ta sẽ ghép được 13 số với 12 số mà không số nào phải chung bạn. Đó chính là điều ông khoác lác nói, và điều đó không thể có. Hai kết quả khác nhau bất kỳ cũng vậy: số lớn sẽ phải nhét vừa vào số bé. Vậy ai đếm một nhóm đồ vật mà đếm đúng thì cũng ra cùng một số.

Chuyện những chiếc tách tối qua giờ cũng có lý do. Giả sử hôm nay 7 tách đặt vừa khít 7 đĩa. Ngày mai, liệu tách nào cũng đứng riêng một đĩa mà vẫn dư một đĩa trống? Thế thì 7 tách đứng trên 6 đĩa mà không phải chung. Hay liệu đĩa nào cũng có một tách mà vẫn thừa ra một tách? Thế thì 7 đĩa được chia mỗi đĩa một tách riêng, mà chỉ từ 6 tách. Cả hai đều là lời của ông khoác lác. Trong một ngôi nhà hữu hạn, kín là kín.

## Điều chắc chắn phải lặp lại

Điều vừa chứng minh có tên riêng: **nguyên lý Dirichlet**, còn gọi là nguyên lý chuồng bồ câu. Số vật nhiều hơn số chỗ thì có một chỗ chứa ít nhất hai vật. Cái khéo là nhìn ra được lấy gì làm chỗ.

Sáng nay Oliver phải mặc quần áo trong bóng tối, vì Euclid nằm ngủ trên bao diêm. Trong ngăn kéo, tất ba màu lẫn lộn cả. Phải lấy ra mấy chiếc thì chắc chắn có hai chiếc cùng màu? Bốn chiếc là đủ. Chỗ ở đây là màu, mà chỉ có ba màu. Lấy ba chiếc thì có thể mỗi chiếc một màu.

Trường nào có 367 học sinh thì có hai em trùng ngày sinh nhật, vì năm nhuận cũng chỉ có 366 ngày.

Ở ví dụ sau, chỗ được giấu kỹ hơn. Hãy viết ra sáu số tự nhiên bất kỳ, chẳng hạn 12, 27, 31, 44, 58 và 60. Bao giờ cũng có hai số mà hiệu chia hết cho 5. Vì sao? Đem mỗi số chia cho 5 và xem số dư. Số dư là 0, 1, 2, 3 hoặc 4, và năm số dư ấy chính là năm chỗ:

| Số dư | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Các số | 60 | 31 | 12; 27 | 58 | 44 |

Hai số có cùng số dư thì mỗi số là một bội của 5 cộng với cùng số dư ấy, nên khi trừ, số dư mất đi. Ở đây $27-12=15$. Năm số thì chưa chắc đủ, cứ xem 0, 1, 2, 3 và 4 thì biết.

Rồi bác trực đêm bưng bánh nướng ra trên một chiếc khay vuông cạnh 20 cm. Có năm chiếc bánh. Alice chẳng cần nhìn đã nói rằng có hai chiếc mà tâm cách nhau chưa đến 15 cm. Trong đầu, cô đã chia chiếc khay thành bốn mảnh vuông cạnh 10 cm. Năm chiếc bánh, bốn mảnh vuông, vậy có hai tâm nằm trong cùng một mảnh. Tâm nào rơi đúng vào đường chia thì muốn tính cho mảnh nào cũng được. Mà trong một mảnh như thế, hai điểm xa nhau nhất là hai góc đối diện, cách nhau $\sqrt{10^2+10^2}\approx14{,}1$ cm theo định lý Pythagoras.

![Hình 3. Năm chiếc bánh trên khay và bốn mảnh vuông trong đầu Alice. Dù bánh nằm thế nào, vẫn có hai tâm rơi vào cùng một mảnh.](figs/03-vi.svg)

Bây giờ thì Oliver đã hiểu, và cậu bước quá một bước. Mười ba chiếc ô, mười hai lỗ, cậu tuyên bố, vậy lỗ nào cũng có ít nhất một chiếc, và một lỗ có hai chiếc! Có đúng thế không? Hãy tìm chỗ sai trước khi đọc tiếp.

![Hình 4. Ba cách cắm 13 chiếc ô vào 12 lỗ. Cách nào cũng có một lỗ chứa ít nhất hai chiếc. Ngoài điều đó ra, chúng chẳng có gì giống nhau.](figs/04-vi.svg)

Sai ở nửa đầu câu. Cả mười ba chiếc có thể chen nhau trong một lỗ, và khi ấy mười một lỗ kia trống không. Nguyên lý chỉ hứa rằng có một chỗ bị chen. Chỗ nào, chen bao nhiêu vật, thì nó để ngỏ, và những chỗ khác có thể trống.

## Hữu hạn và vô hạn

Lấy bớt một chiếc khỏi một nhóm hữu hạn thì phần còn lại thật sự nhỏ hơn. Vì nếu 12 chiếc ô ghép cặp được với 11 chiếc trong số đó, hay với ít hơn nữa, thì tức là 12 vật nằm trong nhiều nhất 11 chỗ mà không phải chung. Trong thế giới hữu hạn, toàn bộ lớn hơn mọi phần không trọn vẹn của nó, và chiếc bánh tối qua đã nói đúng.

Thế còn các phòng 0, 1, 2, 3, ...? Giả sử chúng hữu hạn, nghĩa là ghép cặp được với các số từ 1 đến $n$. Khi đó $n+1$ căn phòng từ 0 đến $n$ phải có mỗi phòng một bạn cặp riêng trong vỏn vẹn $n$ số. Lại là ông khoác lác rồi. Vậy các phòng không hữu hạn, dù ta thử với $n$ nào. Một nhóm như thế gọi là **vô hạn**.

Chỗ này có một cái bẫy. Nếu có người đi dọc hành lang và đếm từng cửa, cửa nào rồi cũng đến lượt. Thế chẳng phải là đếm được hết hay sao? Đúng là với mỗi cánh cửa, có một ngày người ấy đi tới. Nhưng hữu hạn là chuyện khác: có một ngày người ấy đã đi hết mọi cửa. Chương 2 đã dặn rằng "với mỗi" và "có một" thì không được đổi chỗ cho nhau.

![Hình 5. Cùng một cách dời trong một nhóm hữu hạn và một nhóm vô hạn. Ở giá ô, chiếc cuối quay về lỗ đầu. Trong hành lang, không ai phải quay về.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Cái gì dựa trên cái gì. Một chứng minh, mỗi lần đậy một lỗ, đỡ tất cả những điều còn lại.](figs/06-vi.svg)

Chiếc ô của Alice không vào giá được, và giờ thì ai cũng nói được vì sao. Bác trực đêm bèn giương nó ra, đặt xuống sàn cho ráo nước. Euclid, vốn nhìn là nhận ra ngay một cái lều, liền dọn vào ở.

::: {.verse}
**Tìm tất trong đêm**

| Đêm đen, tất lẫn ba màu,
| Quờ tay một chiếc, biết đâu mà lần.
| Hai rồi ba, vẫn phân vân,
| Ba màu ba chiếc, chân trần lạnh căm.
|
| Thêm vào chiếc nữa tay cầm,
| Bốn thì có cặp, trăng rằm chẳng cần.
| Màu gì thì chịu, khó phân,
| Sáng ra nhìn xuống bàn chân sẽ tường.
:::

Đúng lúc ấy chuông cửa reo, và một cậu bé đưa vào một bức điện tín. Bác trực đêm đọc, lật mặt sau, rồi đọc lại từ đầu. CHIỀU NAY CHÚNG TÔI ĐẾN. ĐẾN TẤT CẢ. GIỮA HAI ANH EM BẤT KỲ TRONG NHÀ LUÔN CÓ MỘT NGƯỜI NỮA. NHỜ CHUẨN BỊ PHÒNG. KÝ TÊN: CÁC PHÂN SỐ. Bác ngước nhìn bảng treo chìa khóa. Với những vị khách như thế, ai vào phòng đầu tiên, và ai là người kế tiếp?

## Bí mật toán học

> **Hữu hạn và vô hạn.** Một tập hợp là **hữu hạn** nếu nó cùng lực lượng với $\{1,2,\dots,n\}$, với một số tự nhiên $n$ nào đó. Khi $n=0$, danh sách ấy không có số nào, và tập hợp là tập rỗng. Tập hợp không hữu hạn gọi là **vô hạn**.
>
> **Nguyên lý Dirichlet.** Không có đơn ánh nào từ $n+1$ vật vào $n$ chỗ. Nếu số vật nhiều hơn số chỗ thì có một chỗ chứa ít nhất hai vật.
>
> **Đếm đúng thì chỉ ra một số.** Một tập hợp hữu hạn cùng lực lượng với $\{1,\dots,n\}$ cho đúng một số $n$.
>
> **Kín là kín.** Một tập hợp hữu hạn không bao giờ cùng lực lượng với một **tập con thực sự** của nó, tức là với một phần còn thiếu ít nhất một phần tử. Tập hợp các số tự nhiên thì có, nên nó vô hạn.

"Đơn ánh" nghĩa là không có hai vật nào chung một chỗ. Dấu ngoặc nhọn ôm các phần tử của một tập hợp: $\{1,2,3\}$ là tập hợp gồm các số 1, 2 và 3.

Viết bằng chữ cái thì chứng minh rất ngắn. Với $n=1$, hai vật ở một chỗ thì phải chung chỗ. Với bước quy nạp, cho $n\ge2$ và giả sử $f$ là một đơn ánh từ $\{1,\dots,n+1\}$ vào $\{1,\dots,n\}$. Ở đây $f(k)$ là chỗ của vật $k$. Nếu ở chỗ cuối $n$ là vật $n+1$, hoặc không có vật nào, ta chỉ việc bỏ vật $n+1$ ra. Nếu ở chỗ cuối là một vật $k$ khác, ta chuyển nó sang chỗ $f(n+1)$ rồi bỏ vật $n+1$ ra. Cả hai trường hợp đều cho một đơn ánh từ $\{1,\dots,n\}$ vào $\{1,\dots,n-1\}$, mà ở bước trước đã biết là không có.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hữu hạn | Giá ô mười hai lỗ | Nói rõ khi nào đếm thì có lúc xong |
| Bịt từng lỗ một | Ông khoác lác bên giá ô | Một chứng minh cho mọi số cùng lúc |
| Đếm chỉ ra một số | Đếm từ cửa, đếm từ tường | Lý do để câu hỏi "có mấy cái?" chỉ có một câu trả lời |
| Nguyên lý Dirichlet | Bốn chiếc tất, ba màu | Biết có điều lặp lại, dù không biết ở đâu |
| Vô hạn | Hành lang không ai phải quay về | Nơi những quy tắc học từ bánh và tách không còn dùng được |

## Thử nghĩ xem

1. Một bộ bài có bốn chất. Không nhìn, phải rút mấy lá thì chắc chắn có hai lá cùng chất?
2. Một thị trấn có 1200 người, và không ai có quá 1000 đồng xu. Có chắc hai người nào đó có số đồng xu bằng nhau không?
3. Chứng tỏ rằng trong 11 số tự nhiên bất kỳ, có hai số cùng chữ số tận cùng.
4. Có 13 lá thư trong 12 hộp thư. Có chắc là có một hộp chứa đúng hai lá không?
5. Với hành lang của khu nhà phụ, chứng minh bằng những chiếc đĩa đậy hỏng ở chỗ nào?

::: {.answers}
**Lời giải.** 1. Năm lá. Bốn chất là bốn chỗ, và bốn lá có thể thuộc bốn chất khác nhau. 2. Có. Số đồng xu có thể là từ 0 đến 1000, tức là 1001 chỗ cho 1200 người. 3. Có mười chữ số tận cùng, từ 0 đến 9, mà có mười một số. 4. Không. Chỉ chắc là có một hộp chứa ít nhất hai lá. Cả 13 lá có thể nằm trong một hộp, và khi ấy không hộp nào chứa đúng hai lá. 5. Không có cánh cửa cuối cùng để bắt đầu. Còn nếu đóng một cửa bất kỳ thì các cửa còn lại vẫn cùng cỡ như trước, nên không bao giờ xuống tới bước 2 vật ở 1 chỗ.
:::

## Ghi chú lịch sử

**Đếm tóc trên đầu.** Nguyên lý này thường mang tên nhà toán học Dirichlet, người đã dùng nó năm 1834. Nhưng nó có từ trước đó. Năm 1622, tu sĩ dòng Tên người Pháp Jean Leurechon viết rằng phải có hai người có số sợi tóc bằng nhau. Năm 1624, một cuốn sách đố vui bằng tiếng Pháp nêu lý do bằng những số nhỏ: có 100 người, và không đầu nào quá 99 sợi tóc. Chín mươi chín người đầu có thể có 1, 2, 3, ... cho đến 99 sợi, thế thì người cuối cùng phải trùng với một người trong số đó. Cuốn sách quên mất người không có sợi tóc nào. Tính cả người ấy thì có 100 chỗ, từ 0 đến 99 sợi, và lý lẽ này cần 101 người.

*Nguồn: B. Rittaud, A. Heeffer, "The Pigeonhole Principle, Two Centuries before Dirichlet", The Mathematical Intelligencer.*

**Vô hạn, nhìn từ phía kia.** Năm 1888, Richard Dedekind lấy đúng điều nghe như nghịch lý ấy làm định nghĩa. Với ông, một tập hợp là vô hạn nếu nó ghép cặp được với một phần không trọn vẹn của chính nó. Tập hợp nào không vô hạn theo nghĩa ấy thì là hữu hạn.

*Nguồn: Stanford Encyclopedia of Philosophy, "Dedekind's Contributions to the Foundations of Mathematics".*
