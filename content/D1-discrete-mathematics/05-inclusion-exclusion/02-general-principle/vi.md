---
title: Bớt đi, trả lại, rồi lại bớt
form: 2
quote: "Số thư lành lặn của tôi còn thua cả con số 0, và tôi chẳng biết xếp chúng lên giá nào."
by: "Bác phân thư ca đêm, về dòng thứ hai của một phép tính"
---

Trong phòng phân thư có âm một trăm linh một lá thư lành lặn. Bác phân thư ca đêm đọc con số ấy hai lần rồi bỏ mũ xuống. Ba mươi năm nay bác đã làm mất ba lá thư và một chiếc găng tay, nhưng mất nhiều hơn số mình có thì chưa bao giờ.

Mọi chuyện bắt đầu từ mấy con tem. Bưu điện trung tâm muốn tính cả thư mất tem vào thư hỏng, và có $36$ lá như thế. Vậy là bây giờ có bốn danh sách: ướt, rách, có dấu chân, mất tem. Với hai danh sách và ba danh sách thì cả phòng đã biết phải làm gì. Lấy $175$ lá thư làm gốc rồi bớt các danh sách đi:

$$175-(102+88+50+36)=175-276=-101$$

"Rồi sẽ qua thôi ạ," Alice nói. "Có những lá mình đã bớt hai lần, ba lần rồi. Bây giờ thì mình trả lại."

Họ so bốn danh sách theo từng cặp. Bốn danh sách có sáu cặp: danh sách thứ nhất ghép được với ba danh sách kia, danh sách thứ hai thêm hai cặp, danh sách thứ ba thêm một cặp với danh sách cuối. Sáu cặp có chung $184$ lá, và $-101+184=83$. Lần này lại thừa, vì lá nào nằm trong ba danh sách thì đã được trả quá tay. Thế là họ bớt những lá có mặt trong ba danh sách một lúc, rồi sau cùng trả lại những lá có mặt trong cả bốn.

![Hình 1. Sợi dây trên bếp lò lại kín chỗ. Lần này treo trên đó là các danh sách, mỗi nhóm lỗi một tờ.](figs/01-vi.svg)

## Mười sáu danh sách

Một danh sách có tiêu đề như "ướt, mất tem" ghi mọi lá thư vừa ướt vừa mất tem. Tiêu đề không hề nói rằng lá thư ấy không còn lỗi nào khác. Một lá vừa ướt vừa rách lại mất tem cũng có tên ở đây. Danh sách chỉ đòi vài lỗi nhất định, còn về những lỗi khác thì im lặng.

Danh sách đầu tiên không có tiêu đề. Danh sách ấy chẳng đòi gì cả, nên đủ $175$ lá thư đều có tên. Đây là cả sợi dây:

| Tiêu đề có | Số danh sách | Số thư trên đó, cộng lại | Dấu | Kết quả đến lúc này |
|---|---:|---|---:|---:|
| Không lỗi nào | 1 | $175$ | $+$ | 175 |
| Một lỗi | 4 | $102+88+50+36=276$ | $-$ | −101 |
| Hai lỗi | 6 | $60+32+25+28+23+16=184$ | $+$ | 83 |
| Ba lỗi | 4 | $20+18+12+10=60$ | $-$ | 23 |
| Bốn lỗi | 1 | $8$ | $+$ | 31 |

Hàng cuối nói rằng có $31$ lá lành lặn. Nhưng cái bảng này cứ như ngồi không yên. Mới $175$ đã tụt xuống dưới $0$, rồi $83$, rồi $23$, rồi dừng lại, và ta được mời tin vào đúng con số ở chỗ dừng tình cờ ấy.

![Hình 2. Kết quả đung đưa qua lại. Sau danh sách cuối cùng, kết quả đứng yên ở 31.](figs/02-vi.svg)

Hai danh sách thì đúng, ba danh sách cũng đúng. Đó là một quy luật nhìn thấy, mà nhìn thấy thì chưa phải là lý do. Biết đâu với bốn danh sách, một lá thư xui xẻo nào đó bị đếm hai lần, một lá khác không được đếm lần nào, và hai chỗ sai che cho nhau. Là bạn thì bạn làm gì để chắc chắn?

## Một lá thư đi dọc sợi dây

Alice làm như người ta vẫn làm trước một đám đông ồn ào. Cô thôi nhìn đám đông và hỏi chuyện một người.

Cô chọn lá thư số $71$. Lá này ướt, có dấu chân, lại mất tem, nhưng không rách. Ta viết $A$ cho ướt, $B$ cho rách, $C$ cho dấu chân, $D$ cho mất tem. Lá số $71$ có tên trong bao nhiêu danh sách trên dây?

Danh sách nào chỉ đòi những lỗi mà lá này mang thì có tên lá này. Danh sách nào có $B$ trong tiêu đề thì không. Vậy lá số $71$ có mặt ở danh sách không tiêu đề, ở $A$, $C$ và $D$, ở $AC$, $AD$ và $CD$, và ở $ACD$. Đó là tám danh sách, cộng theo dấu thì được

$$1-3+3-1=0$$

Lá thư vào phép tính bốn lần với dấu cộng và ra khỏi đó bốn lần với dấu trừ. Tính xong xuôi thì coi như chưa hề được đếm. Và phải thế mới đúng, vì ta đang đếm thư lành lặn, mà lá số $71$ thì chẳng lành lặn chút nào.

![Hình 3. Mười sáu danh sách. Lá thư số 71 có các lỗi A, C và D, nên có tên trong tám danh sách, bốn mang dấu cộng, bốn mang dấu trừ.](figs/03-vi.svg)

Thư có số lỗi khác thì sao? Lá có hai lỗi nằm trong $1$ danh sách không tiêu đề, $2$ danh sách một lỗi và $1$ danh sách đủ hai lỗi. Lá có bốn lỗi nằm trong cả mười sáu danh sách. Các con số này là người quen cũ ở Chương 3, chính là các hàng của tam giác Pascal, vì một tiêu đề hai lỗi trong bốn lỗi là một cách chọn hai thứ từ bốn thứ.

| Số lỗi của lá thư | Số danh sách có tên lá này | Tính theo dấu | Cộng lại |
|---:|---:|---|---:|
| 0 | 1 | $1$ | 1 |
| 1 | 2 | $1-1$ | 0 |
| 2 | 4 | $1-2+1$ | 0 |
| 3 | 8 | $1-3+3-1$ | 0 |
| 4 | 16 | $1-4+6-4+1$ | 0 |

Hàng nào cũng ra $0$, trừ hàng đầu. Với bốn lỗi, bảng này đã là một chứng minh, vì lá thư nào cũng có hàng của mình trong đó. Nhưng bưu điện trung tâm thừa sức nghĩ ra lỗi thứ năm, rồi lỗi thứ sáu. Ta muốn biết vì sao phần cộng và phần trừ luôn bằng nhau.

## Điệu nhảy

Bác phân thư gỡ tám danh sách của lá số $71$ xuống và đặt lên bàn. Tính bác thích đồ vật nằm thành đôi. Bác đặt tờ không tiêu đề cạnh $A$, đặt $C$ cạnh $AC$, $D$ cạnh $AD$, và $CD$ cạnh $ACD$. Không thừa tờ nào.

![Hình 4. Tám danh sách của lá thư số 71, xếp thành từng đôi. Hai tờ trong một đôi chỉ khác nhau lỗi A, nên một tờ mang dấu cộng, tờ kia mang dấu trừ.](figs/04-vi.svg)

Bạn nhìn thử một đôi bất kỳ. Tiêu đề thứ hai là tiêu đề thứ nhất thêm chữ "ướt". Ngoài ra không khác gì. Tờ này hơn tờ kia đúng một lỗi, nên nếu một tờ có số lỗi chẵn thì tờ kia có số lỗi lẻ, và hai dấu trái nhau. Trong phép tính, mỗi đôi góp $1-1=0$.

Bây giờ mới đến câu hỏi chính: với lá thư hỏng nào cũng làm được như thế chăng? Lấy một lá thư có bao nhiêu lỗi cũng được, miễn là ít nhất một, rồi chọn ra một trong các lỗi ấy. Ta gọi đó là lỗi dẫn nhảy. Mỗi danh sách có tên lá thư này hoặc đòi lỗi dẫn nhảy, hoặc không đòi. Nếu không đòi, hãy viết thêm lỗi dẫn nhảy vào tiêu đề. Lá thư có lỗi ấy, nên cũng có tên trong danh sách mới. Nếu có đòi, hãy gạch lỗi ấy đi. Lá thư vẫn còn tên, vì giờ danh sách đòi ít hơn trước. Vậy danh sách nào cũng có bạn nhảy, hai tờ là bạn nhảy của nhau, và không tờ nào phải đứng ngoài. Mỗi đôi góp $0$, nên cuối cùng lá thư được đếm $0$ lần, dù mang một lỗi hay năm mươi lỗi.

Còn lá thư không có lỗi nào? Oliver thử với lá số $12$. Lá này đi qua trận bão mà chẳng hề hấn gì, chỉ hơi có vẻ ngạc nhiên. Cậu không bắt đầu được. Chẳng có lỗi nào để dẫn nhảy. Lá số $12$ chỉ có tên trong một danh sách, tờ không tiêu đề, và tờ ấy mang dấu cộng. Nhân tiện, Euclid đã ngủ trên chính tờ ấy suốt một tiếng đồng hồ. Vậy mỗi lá thư lành lặn được đếm một lần.

Toàn bộ bí mật chỉ có thế. Mỗi lá thư hỏng tính $0$ lần, mỗi lá lành lặn tính một lần, nên kết quả chính là số thư lành lặn. Có $31$ lá, và ta không cần phải tin nữa.

::: {.verse}
**Điệu nhảy trên dây**

| Trên dây từng cặp cùng nhau,
| Bên thì dấu cộng, bên sau dấu trừ.
| Khác nhau một lỗi, lắc lư,
| Cộng vào thành số không như chưa từng.
| Riêng thư lành lặn ngập ngừng,
| Không mang một lỗi để cùng kết đôi.
| Nhạc tan, từng cặp đi rồi,
| Thư lành còn lại, đếm thôi, một lần.
:::

## Quy tắc và cái giá của nó

Một nhóm lỗi là một tập hợp, ta gọi là $J$. Số lỗi trong nhóm là $\lvert J\rvert$. Gọi $A_J$ là tập hợp mọi thứ có ít nhất các lỗi trong $J$. Nếu $J$ là tập rỗng, viết là $\varnothing$, thì chẳng đòi gì cả, và $A_\varnothing$ gồm tất cả mọi thứ. Khi đó số những thứ không có lỗi nào là

$$\sum_J(-1)^{\lvert J\rvert}\,\lvert A_J\rvert$$

Dấu $\sum$ nghĩa là "cộng hết lại", ở đây là cộng qua mọi nhóm lỗi $J$. Thừa số $(-1)^{\lvert J\rvert}$ chính là dấu cộng hay dấu trừ: bằng $1$ khi $\lvert J\rvert$ chẵn và bằng $-1$ khi $\lvert J\rvert$ lẻ. Thường thì ta gom các danh sách có cùng số lỗi, viết $S_1$ cho tổng của mọi danh sách một lỗi, $S_2$ cho tổng của mọi danh sách hai lỗi, và cứ thế. Nếu có tất cả $N$ thứ thì

$$\text{không lỗi}=N-S_1+S_2-S_3+S_4-\cdots$$

Đó là **nguyên lý bao hàm và loại trừ**. Ở mục 5.1 ta đếm thư hỏng, ở đây ta đếm thư lành lặn. Vẫn là một quy tắc, vì thư hỏng là phần còn lại: $175-31=144$, và đó chính là $S_1-S_2+S_3-S_4$.

Quy tắc này trả lời một câu hỏi, "bao nhiêu thứ không có lỗi nào", và nhờ thế cả câu "bao nhiêu thứ có ít nhất một lỗi". Rất dễ lỡ miệng hỏi sang một câu khác. Oliver lấy hai tổng đầu, $276-184=92$, rồi tuyên bố có $92$ lá mang đúng một lỗi. Nhưng một lá có hai lỗi được tính hai lần trong $276$ và một lần trong $184$, nên vẫn còn nằm lại trong số $92$. Thật ra chỉ có $56$ lá mang đúng một lỗi.

![Hình 5. Vẫn 175 lá thư ấy, xếp theo số lỗi. "Không lỗi nào", "ít nhất một" và "đúng một" là ba câu hỏi khác nhau.](figs/05-vi.svg)

Quy tắc cũng có cái giá của nó. Mỗi lỗi có thể có hoặc không có trong tiêu đề, nên cứ thêm một lỗi thì số danh sách tăng lên hai lần. Bốn lỗi cần $16$ danh sách, năm lỗi cần $32$, mười lỗi cần $1024$. Sợi dây sẽ phải chăng hai vòng quanh bến cảng.

## Khi các danh sách giống hệt nhau

Có khi chẳng ai phải viết danh sách nào. Bưu kiện trong phòng phân thư mang số có năm chữ số, từ $00000$ đến $99999$. Có lần bác phân thư tự hỏi bao nhiêu số trong đó có đủ mặt chữ số $1$, chữ số $2$ và chữ số $3$.

Gặp bài nào thuộc loại này cũng nên hỏi ba câu. Tất cả gồm những gì? Ở đây là $100\,000$ con số. Lỗi cần tránh là gì? Chỗ này phải cẩn thận: lỗi là thiếu một chữ số. Thiếu $1$ là một lỗi, thiếu $2$ là lỗi khác, thiếu $3$ là lỗi thứ ba. Và ta có đếm được những thứ mang vài lỗi cho trước không? Khi thiếu chữ số $1$, mỗi vị trí trong năm vị trí nhận một trong $9$ chữ số, nên có $9^5=59\,049$ số. Thiếu $2$ hay thiếu $3$ cũng vậy. Thiếu hai chữ số thì có $8^5=32\,768$ số, thiếu cả ba thì có $7^5=16\,807$ số. Vậy $S_1$ là ba số bằng nhau, $S_2$ cũng là ba số bằng nhau:

$$\begin{aligned}&100\,000-3\cdot59\,049+3\cdot32\,768-16\,807\\&=100\,000-177\,147+98\,304-16\,807=4350\end{aligned}$$

Có tin được không? Ta hỏi thử câu ấy với các số có ba chữ số, vì ở đó ta đã biết đáp số. Một số có ba chữ số mà đủ mặt $1$, $2$ và $3$ thì không còn chỗ cho chữ số nào khác, nên chỉ có $123$, $132$, $213$, $231$, $312$ và $321$. Còn quy tắc cho $1000-3\cdot729+3\cdot512-343=6$.

![Hình 6. Các số có ba chữ số. Bốn thanh là bốn phần của phép tính, và còn lại sáu số.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Con đường đến lý do. Phép tính nói về cả đám đông, còn lý do thì nói về một lá thư.](figs/07-vi.svg)

Đêm đã khuya. Chiếc đồng hồ trên cửa, đung đưa suốt buổi tối mà chẳng được ai khen lấy một câu, hắng giọng:

::: {.verse}
**Chiếc đồng hồ trên cửa**

| Đồng hồ tích tắc nhỏ to:
| "Lúc thừa lúc thiếu, chớ lo, cứ chờ.
| Hỏi từng lá một, bất ngờ,
| Lá nào có lỗi, hai bờ bằng nhau.
| Cộng, trừ xóa sạch còn đâu,
| Lá lành một dấu cộng đầu, đếm thôi."
:::

Bản báo cáo thứ ba được gửi đi. Đến đêm hôm sau, thư của chuyến kế tiếp đã khô, nhưng trời ẩm làm keo trên phong bì bong ra hết. Bác phân thư đang có mười lá thư ở bên này bàn, mười chiếc phong bì trống ở bên kia bàn, thì đèn tắt. Bác vẫn cứ bỏ từng lá thư vào từng phong bì. Khả năng để không lá nào vào đúng chỗ là bao nhiêu?

## Bí mật toán học

> Có $N$ thứ, mỗi thứ có thể mang vài lỗi trong số $n$ lỗi. Với một nhóm lỗi $J$, $A_J$ là tập hợp những thứ có **ít nhất** các lỗi trong $J$, còn $A_\varnothing$ là tập hợp tất cả mọi thứ.
>
> **Nguyên lý bao hàm và loại trừ:** số những thứ không có lỗi nào là $\displaystyle\sum_J(-1)^{\lvert J\rvert}\,\lvert A_J\rvert$, mỗi nhóm $J$ trong $2^n$ nhóm cho một số hạng.
>
> **Vẫn thế, gom lại cho gọn:** gọi $S_j$ là tổng của mọi $\lvert A_J\rvert$ với $\lvert J\rvert=j$. Khi đó $\text{không lỗi}=N-S_1+S_2-S_3+\cdots+(-1)^nS_n$.
>
> **Ít nhất một lỗi:** $N-\text{không lỗi}=S_1-S_2+S_3-\cdots$.
>
> **Vì sao:** với một thứ có ít nhất một lỗi, các nhóm $J$ có đếm thứ ấy chia được thành từng đôi trái dấu. Một thứ không có lỗi nào chỉ được đếm bởi $J=\varnothing$.

Cách đọc các ký hiệu: $\varnothing$ là tập rỗng, một nhóm chẳng có gì bên trong. Số $\lvert J\rvert$ cho biết nhóm có bao nhiêu lỗi, và $(-1)^{\lvert J\rvert}$ bằng $1$ khi số ấy chẵn, bằng $-1$ khi số ấy lẻ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Danh sách chỉ đòi chứ không cấm | Lá số 71 có tên trong tám trên mười sáu danh sách | Hiểu $A_J$ nghĩa là gì |
| Hỏi một lá thư | Ngón tay lần dọc sợi dây | Chứng minh một tổng về cả đám đông |
| Lỗi dẫn nhảy | Danh sách xếp đôi, một cộng một trừ | Thấy vì sao lá thư hỏng cho 0 |
| Danh sách không tiêu đề | Euclid ngủ trên đó | Thấy vì sao lá thư lành lặn cho 1 |
| Ba câu hỏi | Những con số thiếu 1, thiếu 2 hoặc thiếu 3 | Bắt đầu mọi bài thuộc loại này |

## Thử nghĩ xem

1. Lá thư số $30$ bị rách và mất tem, ngoài ra không sao cả. Lá này có tên trong những danh sách nào? Hãy xếp các danh sách ấy thành từng đôi với lỗi dẫn nhảy là "rách".
2. Có bao nhiêu số có bốn chữ số, từ $0000$ đến $9999$, có đủ mặt $1$, $2$ và $3$?
3. Trong chứng minh, ta đã chọn một lỗi của lá thư. Nếu chọn một lỗi khác của lá thư ấy thì có sao không?

::: {.answers}
**Lời giải.** 1. Trong bốn danh sách: tờ không tiêu đề, $B$, $D$ và $BD$. Hai đôi là tờ không tiêu đề với $B$, và $D$ với $BD$. Hai tờ mang dấu cộng, hai tờ mang dấu trừ. 2. Quy tắc cho $10^4-3\cdot9^4+3\cdot8^4-7^4=10\,000-19\,683+12\,288-2401=204$. 3. Không sao. Các đôi sẽ khác đi, nhưng mỗi danh sách vẫn có đúng một bạn nhảy trái dấu. Chỉ cần lỗi ấy là lỗi mà lá thư có thật. Nếu chọn phải một lỗi mà lá thư không có, bạn nhảy sẽ là một danh sách không có tên lá thư.
:::

## Ghi chú lịch sử

**Viên sĩ quan và những dấu ngoặc.** Daniel da Silva là sĩ quan hải quân Bồ Đào Nha, dạy hàng hải và thiên văn cho các sĩ quan tương lai. Rồi ông lâm bệnh, và phần lớn công trình toán của ông ra đời trong những năm không còn đứng lớp được nữa. Công trình về lý thuyết số của ông được in ở Lisbon năm 1854, kèm lời ghi rằng ông ốm quá nên chưa viết xong hai chương cuối. Ít ai để ý đến công trình ấy, vì các nhà toán học Bồ Đào Nha thời ấy gần như bị tách khỏi những nơi khác. Trong đó ông viết $S_a$ cho phần của tập hợp $S$ có tính chất $a$. Phần không có tính chất nào trong ba tính chất $a$, $b$, $c$ được ông viết là $S(1-a)(1-b)(1-c)$. Nhân các dấu ngoặc ra, ta được tám số hạng, mang đúng những dấu của các danh sách trong truyện.

*Nguồn: MacTutor History of Mathematics, "Daniel Augusto da Silva"; S. O. Marques, "Um método de Daniel Augusto da Silva", 2012.*
