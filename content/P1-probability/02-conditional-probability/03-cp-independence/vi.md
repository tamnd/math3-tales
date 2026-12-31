---
title: Hai việc chẳng biết gì nhau
form: 2
quote: "Đã thẩm vấn cả hai. Cái đèn không nói gì. Con mèo cố tình không nói gì."
by: "Biên bản phiên tòa, trang 4"
---

Mười giờ sáng thứ hai, tòa xử vụ con mèo kiện khách sạn. Con mèo không đến. Lúc ấy nó ngồi trên bức tường dưới ngọn đèn ga lớn của khách sạn, chỗ nó vẫn ngồi nhiều buổi tối, và rửa một bên tai. Bác làm bánh nói thay cho nó. Bác bảo chính con mèo này thắp ngọn đèn ấy. Hễ nó ngồi trên tường là đèn sáng, vậy mà khách sạn chưa trả nó lấy một con cá. Bác đòi cho nó mỗi tối một con cá trích nhỏ.

Phía khách sạn đáp rằng đèn của khách sạn thì khách sạn thắp, khi nào có người nhớ ra. Có tối đèn sáng, có tối không. Ông quan tòa nhìn bên này, nhìn bên kia, rồi hỏi có sổ sách gì không.

Có sổ. Từ ghế ngồi, người gác cửa tòa án nhìn thấy bức tường, và ông đã ghi lại một trăm tối mùa hè, tối nào cũng vào lúc tám giờ: mèo có ngồi đó không, đèn có sáng không. Trước phiên tòa bác làm bánh đã xem cuốn sổ, và bác giơ nó lên như giơ chiếc cúp. "Mười tám tối mèo ngồi đó mà đèn sáng," bác nói. "Những mười tám tối! Ai dám bảo là tình cờ." Oliver gật đầu. Mười tám là nhiều.

## Bốn ô trong bảng

Alice hỏi: thế những tối còn lại thì sao?

| | Đèn sáng | Đèn tắt | Tất cả |
|---|---:|---:|---:|
| Có mèo trên tường | 18 | 12 | 30 |
| Vắng mèo | 42 | 28 | 70 |
| Tất cả | 60 | 40 | 100 |

Có một điều rõ ngay. Câu "hễ nó ngồi đó là đèn sáng" không đúng, vì có mười hai tối nó ngồi trong bóng tối. Nhưng con số mười tám vẫn còn đấy, và bác làm bánh bám chặt lấy nó.

Vậy hãy tính cho cẩn thận. Ta mở cuốn sổ ra ở một trang bất kỳ, mỗi trang trong 100 trang nặng như nhau. Mọi xác suất trong vụ này đều là xác suất của một trang như thế. Đèn sáng với xác suất $\frac{60}{100}=\frac35$. Bây giờ có người nói nhỏ rằng ở trang này có con mèo trên tường. Cây thước gạch bảy mươi trang, còn lại $30$ trang. Trong đó $18$ trang có đèn sáng:

$$\frac{18}{30}=\frac35.$$

Vẫn con số ấy. Tin về con mèo không làm nó thay đổi chút nào.

![Hình 1. Một trăm trang sổ. Bên trên là những trang có mèo, bên dưới là những trang vắng mèo. Hàng nào cũng có mười trang, và sáu trang có đèn sáng.](figs/01-vi.svg)

Hỏi theo chiều ngược lại cũng thế. Trong một trăm trang, con mèo có mặt ở $30$ trang. Trong $60$ trang có đèn sáng, nó có mặt ở $18$ trang, lại là $\frac3{10}$. Nghe tin về cái đèn, ta không biết thêm gì về con mèo. Khi ấy ta nói hai biến cố **độc lập** với nhau.

Còn mười tám tối kia? Đó chính là con số ta gặp khi hai bên chẳng liên quan gì đến nhau. Trong ba mươi tối có mèo, đèn sáng ba phần năm, cũng như trong tất cả các tối, và ba phần năm của ba mươi là mười tám.

::: {.verse}
**Lời khai của ngọn đèn**

| Mười đêm đèn sáng sáu đêm,
| Mèo ngồi cũng thế, chẳng thêm đêm nào.
| Đêm mèo đi vắng thì sao?
| Vẫn mười được sáu, chẳng hao chút gì.
| Nghe tin mèo đến, mèo đi,
| Đèn kia sáng tắt vẫn y như thường.
:::

## Một quy tắc không cần phép chia

Viên thư ký muốn có một dòng để ghi vào hồ sơ, và ông không ưa chữ "tin". Có ngay. Gọi $A$ là "đèn sáng", $B$ là "có mèo trên tường". Xác suất để cả hai cùng xảy ra bằng tích hai xác suất:

$$\mathbb P(A\cap B)=\mathbb P(A)\,\mathbb P(B),\qquad\frac{18}{100}=\frac{60}{100}\cdot\frac{30}{100}.$$

Theo công thức nhân xác suất ở truyện trước, xác suất cả hai cùng xảy ra là $\mathbb P(B)\,\mathbb P(A\mid B)$. Vậy dòng mới này nói rằng $\mathbb P(A\mid B)$ chính là $\mathbb P(A)$, miễn là $\mathbb P(B)$ khác $0$. Viết theo cách mới thì hai biến cố đứng ngang hàng nhau. Và nhờ không phải chia, quy tắc này dùng được cả cho những việc không bao giờ xảy ra. Trong cuốn sổ không trang nào có tuyết. Tuyết có xác suất $0$, tuyết và đèn sáng cùng lúc có xác suất $0$, mà $0=\frac{60}{100}\cdot0$. Vậy theo quy tắc này, tuyết độc lập với đèn. Một việc có xác suất $1$ cũng vậy.

Sang mùa đông lại phải cẩn thận. Người gác cửa còn một cuốn sổ mùa đông.

| Mùa đông | Đèn sáng | Đèn tắt | Tất cả |
|---|---:|---:|---:|
| Có mèo trên tường | 28 | 2 | 30 |
| Vắng mèo | 32 | 38 | 70 |
| Tất cả | 60 | 40 | 100 |

Vẫn $60$ tối đèn sáng, vẫn $30$ tối có mèo. Nhưng số tối có cả hai là $28$, không phải $18$. Vào mùa đông, tin "con mèo ở trên tường" nâng xác suất đèn sáng từ $0{,}6$ lên $\frac{28}{30}\approx0{,}93$. Vậy chỉ nhìn hai xác suất riêng lẻ thì không biết được hai biến cố có độc lập hay không. Phải biết xác suất để cả hai cùng xảy ra.

![Hình 2. Mỗi cuốn sổ là một hình vuông cạnh 1. Cột trái là những trang có mèo, cột phải là những trang vắng mèo. Mùa hè, hai cột sáng đến cùng một độ cao 0,6. Mùa đông thì không.](figs/02-vi.svg)

"Thế thì mùa đông đúng là nó thắp đèn," bác làm bánh nói. Oliver đem ra thử. Năm lần cậu đặt con mèo lên tường khi đèn đang tắt, và lần nào cũng chẳng có gì sáng lên, chỉ có con mèo nổi nóng. Alice nghĩ có khi chuyện xảy ra theo chiều ngược lại: đèn ga làm bức tường ấm lên, mà mùa đông thì mèo thích chỗ ấm. Nhưng đó mới là phỏng đoán, phải đợi trời lạnh mới thử được. Cuốn sổ chỉ cho thấy hai việc đi cùng nhau. Nó không cho biết vì sao.

## Không có gì chung

Lúc này Oliver tin rằng mình đã hiểu. Đèn sáng và đèn tắt không có gì chung, cậu nghĩ, vậy chúng độc lập.

Đúng là chúng không bao giờ cùng xảy ra. Nhưng chính vì thế mà chúng không độc lập. Nghe tin đèn sáng, xác suất đèn tắt rơi từ $\frac{40}{100}$ xuống $0$. Vậy biến cố này cho ta biết rất nhiều về biến cố kia. Quy tắc cũng thấy ngay: xác suất cả hai cùng xảy ra là $0$, còn tích là $\frac{60}{100}\cdot\frac{40}{100}=\frac{24}{100}$. Xung khắc là một kiểu phụ thuộc vào nhau. Đèn và mèo mùa đông là một kiểu khác.

| | Hai biến cố xung khắc | Hai biến cố độc lập |
|---|---|---|
| Có thể cùng xảy ra không? | không bao giờ | có, nếu cả hai có xác suất lớn hơn 0 |
| Biến cố này cho biết gì về biến cố kia? | rằng nó không xảy ra | không cho biết gì |
| Xác suất cả hai cùng xảy ra | 0 | bằng tích |
| Ví dụ | đèn sáng, đèn tắt | đèn sáng, có mèo trên tường |

![Hình 3. Một tin làm xác suất thay đổi ra sao. Thanh xám là trước khi nghe tin, thanh cam là sau khi nghe tin.](figs/03-vi.svg)

Còn con mèo vắng mặt thì cho biết gì? Trong $70$ trang vắng mèo, đèn sáng $42$ lần, và $\frac{42}{70}=\frac35$. Cũng không cho biết gì. Đây không phải là do ta khéo chọn số. Đèn sáng ở $60$ trang. Mèo có mặt ở ba phần mười số trang ấy, tức là $18$, nên nó vắng ở bảy phần mười còn lại, tức là $42$. Mà bảy phần mười cũng đúng là tỉ lệ các tối vắng mèo trong cả cuốn sổ, $70$ trên $100$. Viết bằng chữ: lấy xác suất đèn sáng, bỏ đi phần có mèo, thì còn lại phần vắng mèo,

$$\mathbb P(A)-\mathbb P(A)\,\mathbb P(B)=\mathbb P(A)\,\bigl(1-\mathbb P(B)\bigr).$$

Vậy nếu $A$ và $B$ độc lập thì $A$ và "không $B$" cũng độc lập. Thay $A$ bằng "không $A$" cũng làm y như thế. Trong bảng, một ô theo đúng quy tắc tích thì cả bốn ô đều theo.

## Ba biến cố thông đồng

Tan phiên tòa, phải có người bế con mèo về, mà nó hay cào. Alice và Oliver mỗi người tung một đồng xu. Ông quan tòa vốn thích chuyện rắc rối nên xét ba biến cố: Alice tung ra mặt ngửa, Oliver tung ra mặt ngửa, và hai đồng xu giống nhau. Ta giả thiết bốn trường hợp có cùng trọng số $\frac14$.

| Alice, Oliver | Alice ngửa | Oliver ngửa | Hai đồng giống nhau |
|---|:---:|:---:|:---:|
| ngửa, ngửa | có | có | có |
| ngửa, sấp | có | không | không |
| sấp, ngửa | không | có | không |
| sấp, sấp | không | không | có |

Mỗi biến cố có xác suất $\frac12$. Lấy hai biến cố nào cũng được, chúng cùng xảy ra trong một trên bốn trường hợp, $\frac14=\frac12\cdot\frac12$. Vậy cứ từng đôi một thì chúng độc lập. Nếu ông quan tòa chỉ nghe rằng Alice tung ra mặt ngửa, ông không biết thêm gì về chuyện hai đồng có giống nhau không.

Nhưng nếu ông nghe cả hai tin, Alice ngửa và Oliver ngửa, thì ông biết ngay hai đồng giống nhau. Nếu cả ba độc lập thì xác suất để cả ba cùng xảy ra phải là $\frac12\cdot\frac12\cdot\frac12=\frac18$. Nhưng ở đây xác suất ấy là $\frac14$.

![Hình 4. Bốn trường hợp của hai đồng xu. Hai biến cố nào cũng gặp nhau ở một ô, và cả ba cũng gặp nhau ở chính ô ấy.](figs/04-vi.svg)

Vì thế, ba biến cố trở lên chỉ được gọi là độc lập khi quy tắc tích đúng với mọi nhóm hữu hạn chọn ra từ chúng: mọi nhóm hai, mọi nhóm ba, và cứ thế. Khi ấy cũng như trước, thay biến cố nào bằng biến cố đối của nó, cả họ vẫn độc lập.

## Ba ngọn đèn ở cầu thang

Cầu thang của tòa rất tối, mà ông quan tòa thì không còn trẻ. Bác thợ xây đã mắc ở đó ba ngọn đèn. Mỗi tối, mỗi ngọn sáng với xác suất $0{,}9$. Nếu chúng hỏng độc lập với nhau thì được phép nhân. Cả ba cùng sáng với xác suất $0{,}9\cdot0{,}9\cdot0{,}9=0{,}729$. Cả ba cùng tắt với xác suất $0{,}1\cdot0{,}1\cdot0{,}1=0{,}001$, nên có ít nhất một ngọn sáng với xác suất $0{,}999$. Trên tờ tính tiền, bác thợ xây ghi: một nghìn tối mới có một tối phải đi mò.

Sổ của người gác cửa lại ghi khác. Cứ mười tối thì một tối cầu thang tối om.

::: {.verse}
**Phép tính của bác thợ xây**

| Ba ngọn đèn cầu thang,
| Dễ gì cùng tắt hết?
| Bác thợ nhân kỹ càng,
| Rồi ngủ giấc mê mệt.
|
| Ba ngọn chung vòi ga,
| Có người đem khóa lại.
| Cầu thang, ông quan tòa
| Mò từng bậc, mò mãi.
:::

Cả ba ngọn đèn cùng nối vào một ống ga. Chúng không hỏng vì chuyện gì khác, chỉ có khi ống bị khóa thì cả ba cùng tắt một lúc. Mỗi ngọn vẫn sáng với xác suất $0{,}9$, vậy con số ấy không sai. Nhưng bây giờ xác suất cả ba cùng tắt là $0{,}1$, gấp một trăm lần con số trên tờ tính tiền. Cái sai nằm ở hai chữ "độc lập", mà tờ tính tiền chẳng nhắc đến.

![Hình 5. Bên trái, ba ngọn đèn, mỗi ngọn một ống. Bên phải, ba ngọn đèn chung một ống. Xét riêng từng ngọn thì đèn vẫn tốt như trước.](figs/05-vi.svg)

Vậy độc lập từ đâu mà có? Có hai đường, và lần nào ta cũng nên nói rõ mình đi đường nào.

| | Ta gặp ở đâu | Cần có gì |
|---|---|---|
| Tính ra được | cuốn sổ mùa hè, "Alice ngửa" và "hai đồng giống nhau" | mọi trọng số, rồi thử quy tắc tích |
| Giả thiết | hai đồng xu, ba ngọn đèn mỗi ngọn một ống | một lý do: không chung ống, không chung bàn tay nào |

Sổ ghi những buổi tối có thật hiếm khi gọn gàng như vậy. Dù đèn và mèo đúng là chẳng liên quan gì đến nhau, trong ô kia vẫn có thể là $16$ hay $20$, chỉ do tình cờ. Đếm như thế thì gần với xác suất thật đến đâu là chuyện của Chương 10.

## Con đường đã đi

![Hình 6. Từ một cuốn sổ ghi các buổi tối đến một câu hỏi không được quên.](figs/06-vi.svg)

Bản án rất ngắn. Con mèo không được trả lương. Dù vậy khách sạn vẫn gửi cho nó một con cá trích, và viên thư ký ghi rằng con cá đến không vì lý do gì. Bác thợ xây phải lắp thêm hai cái ống.

Ông quan tòa đọc bản án, một tay cầm giấy, một tay giữ cho áo choàng khỏi bung ra. Tuần trước cái áo còn hai mươi tư chiếc cúc. Bây giờ không còn chiếc nào, và ông không thích ai hỏi chuyện ấy. Ta chỉ nghe được chừng này: có hai con xúc xắc trong vụ ấy, và lần gieo nào cũng chẳng biết gì về lần gieo trước. Trong một trò chơi như thế, người ta trụ được bao lâu?

## Bí mật toán học

> **Hai biến cố độc lập:** $A$ và $B$ độc lập nếu $\mathbb P(A\cap B)=\mathbb P(A)\,\mathbb P(B)$.
>
> **Ý nghĩa:** nếu $\mathbb P(B)>0$ thì điều này cũng chính là $\mathbb P(A\mid B)=\mathbb P(A)$.
>
> **Biến cố đối:** nếu $A$ và $B$ độc lập thì $A$ và "không $B$" cũng độc lập, "không $A$" và $B$ cũng vậy.
>
> **Nhiều biến cố:** một họ biến cố là độc lập nếu với mỗi nhóm hữu hạn chọn từ họ ấy, xác suất để cả nhóm cùng xảy ra bằng tích các xác suất riêng lẻ. Chỉ thử từng đôi một thì chưa đủ.
>
> **Chú ý:** hai biến cố xung khắc mà cả hai có xác suất lớn hơn $0$ thì không bao giờ độc lập.

Dấu $\cap$ có nghĩa là cả hai cùng xảy ra. Định nghĩa này là một quy tắc về xác suất. Nó không nói gì về nguyên nhân, và nếu chỉ đọc câu chữ thì không nhận ra được.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Độc lập | 18 trên 30, 60 trên 100 | Nhận ra một tin không làm thay đổi gì |
| Quy tắc tích | Hình vuông có đường ranh thẳng | Để thử, hoặc để tính |
| Xung khắc | Đèn sáng, đèn tắt | Không nhầm xung khắc với độc lập |
| Từng đôi thì chưa đủ | Hai đồng xu giống nhau | Xét ba biến cố trở lên |
| Nguyên nhân chung | Ba ngọn đèn chung một ống | Nhìn kỹ rồi hãy nhân |

## Thử nghĩ xem

1. Tối nay trời mưa với xác suất $0{,}4$, ban nhạc chơi với xác suất $0{,}5$, và có ít nhất một trong hai việc ấy với xác suất $0{,}7$. Hai việc có độc lập không?
2. Gieo hai con xúc xắc. "Con thứ nhất ra số chẵn" và "tổng bằng 7" có độc lập không? Còn với tổng bằng 8?
3. Một biến cố có thể độc lập với chính nó không?

::: {.answers}
**Lời giải.** 1. Trong $0{,}4+0{,}5$, những tối có cả hai việc được tính hai lần, nên xác suất cả hai cùng xảy ra là $0{,}4+0{,}5-0{,}7=0{,}2$. Số ấy bằng $0{,}4\cdot0{,}5$, vậy chúng độc lập. 2. Có $36$ trường hợp nặng như nhau. Tổng bằng 7 trong sáu trường hợp, trong đó ba trường hợp có con thứ nhất ra số chẵn. Xác suất cả hai cùng xảy ra là $\frac3{36}$, mà $\frac12\cdot\frac6{36}$ cũng bằng thế: độc lập. Tổng bằng 8 trong năm trường hợp $2+6$, $3+5$, $4+4$, $5+3$ và $6+2$, và cũng có ba trường hợp con thứ nhất ra số chẵn. Nhưng $\frac12\cdot\frac5{36}$ nhỏ hơn $\frac3{36}$: không độc lập. 3. Khi ấy phải có $\mathbb P(A)=\mathbb P(A)\cdot\mathbb P(A)$. Điều này chỉ đúng khi xác suất là $0$ hoặc $1$.
:::

## Ghi chú lịch sử

**Sáu con số trước tòa.** Năm 1964 một phụ nữ bị cướp ở Los Angeles, và một cặp vợ chồng phải ra trước bồi thẩm đoàn. Công tố viên mời một giảng viên toán đến và lấy sáu chi tiết từ lời các nhân chứng, chẳng hạn chiếc ô tô có phần màu vàng, hay mái tóc buộc đuôi ngựa. Ông gán cho mỗi chi tiết một con số, nhân tất cả lại và được một phần 12 triệu. Bồi thẩm đoàn kết luận hai vợ chồng có tội. Năm 1968, Tòa án Tối cao California hủy bản án đối với người chồng. Tòa không thấy có chứng cứ nào cho cả sáu con số, và cho rằng "sự độc lập thống kê của sáu yếu tố" chưa được chứng minh thỏa đáng. Tòa cũng nói rằng dù con số ấy có đúng thì nó vẫn chưa trả lời được câu hỏi ai có tội. Các thẩm phán viết rằng toán học giúp ta đi tìm sự thật, nhưng "không được bỏ bùa" người đi tìm.

*Nguồn: People v. Collins, 68 Cal.2d 319 (1968), Tòa án Tối cao California, Trường Luật Stanford, scocal.stanford.edu.*
